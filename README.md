# wmdb — Windows Media Player 12 library database

What the Windows Media Player 12 media library database is, and how to read it:

```
%LOCALAPPDATA%\Microsoft\Media Player\CurrentDatabase_400.wmdb
```

**Short answer: it is a SQL Server Compact Edition (SSCE / SQL CE) 4.0 database.**
Open it with the standard SQL Server Compact 4.0 ADO.NET provider
(`System.Data.SqlServerCe`) and query it with plain SQL. No custom parser is needed.

The file is not ESE/Jet (`esentutl /mh` gives Jet error -1206). `wmp.dll` embeds the SQL CE
storage engine (its `SSCE Database` magic check, `sqlce_se_mem` allocations and the
`HeaderPage`/`DataPage`/`BtreePage`/`LvPage` class names are in the DLL). Verified
2026-12-24 on `CurrentDatabase_400.wmdb` from WMP 12 (Windows 11): the SQL CE 4.0 provider
opens the file unchanged and reports server version 4.0.8902.1.

Answer on Reverse Engineering Stack Exchange:
https://reverseengineering.stackexchange.com/a/33808

---

## Quick start — SQL CE provider (recommended)

1. Get the runtime DLLs. NuGet package `Umbraco.SqlServerCE` 4.0.0.1 has everything:
   - `lib/net472/System.Data.SqlServerCe.dll`
   - `runtimes/win-x64/native/sqlceme40.dll`, `sqlcese40.dll`, `sqlceca40.dll`, `sqlceqp40.dll`,
     `sqlcecompact40.dll`, `sqlceer40EN.dll` (+ `msvcr90.dll`)

   Put the managed DLL and the native DLLs in one folder (`$Bin`).

2. Copy the database first (WMP locks it while running), then use **Windows PowerShell 5.1**
   (`.NET Framework`), not PowerShell 7:

   ```powershell
   $env:PATH = "$Bin;$env:PATH"
   [Reflection.Assembly]::LoadFrom("$Bin\System.Data.SqlServerCe.dll") | Out-Null
   $cn = New-Object System.Data.SqlServerCe.SqlCeConnection(
       "Data Source=C:\path\copy.wmdb;Mode=Read Only;Temp File Directory=C:\temp\sqlce;")
   $cn.Open()
   $cmd = $cn.CreateCommand()
   $cmd.CommandText = "SELECT TOP 10 [Track.Title], [Artist.Name], [Track.FileUrl] FROM MusicCore"
   $r = $cmd.ExecuteReader(); while ($r.Read()) { $r.GetValue(0) } ; $r.Close()
   ```

   `Mode=Read Only` needs `Temp File Directory=...`; without it the provider says
   *"Opening a database as read-only requires a temp path to be specified"*.

3. `sqlce/sqlce_read.ps1` does the same end to end (tables list + row count + sample rows).

## Schema

15 tables, 508 columns. Full column list, types, nullability and indexes:
[`sqlce/schema.md`](sqlce/schema.md) (machine readable: `sqlce/schema.json`).

| Table | Columns | Rows* | | Table | Columns | Rows* |
|---|---|---|---|---|---|---|
| DeletedFilesCore | 6 | 51 | | PhotoCore | 37 | 231 |
| DeviceCore | 50 | 2 | | PhotoExtended | 9 | 231 |
| DeviceMediaCore | 26 | 0 | | PlaylistCore | 67 | 13 |
| DeviceShareCore | 8 | 0 | | RadioCore | 23 | 0 |
| MetadataRequestCore | 12 | 33 | | UserCore | 14 | 1 |
| MusicCore | 67 | 6903 | | VideoCore | 58 | 9 |
| MusicExtended | 52 | 6903 | | VideoExtended | 36 | 9 |
| OtherCore | 43 | 0 | | | | |

\* rows in one sample library.

Example columns of `MusicCore`: `Track.Key ulong`, `Track.Title nvarchar(4000)`,
`Track.FileUrl nvarchar(4000)`, `Track.FileUrlExText ntext`, `Track.Duration ulong`,
`Track.YearReleased ulong`, `Track.FileSize ubigint`, `Track.AudioFormat uniqueidentifier`,
`Track.MediaClassPrimaryId uniqueidentifier`, `Artist.Name nvarchar(4000)`,
`Album.Title nvarchar(4000)`, `Album.AlbumArtist nvarchar(4000)`, `Genre.Name nvarchar(4000)`,
`User.Rating ulong`, `User.Playcount.Total ulong`, `Track.HasHMEACL bit`, …

Note on SQL CE: `INFORMATION_SCHEMA.TABLES`, `.COLUMNS`, `.INDEXES` and `.KEY_COLUMN_USAGE`
work; `CLUSTERED` must be bracketed in queries.

## Container format notes (page level)

The full page-level write-up, code anchors from `wmp.dll`, and open questions are in
[wmdb-format.md](wmdb-format.md). Summary:

| Layer | Finding |
|---|---|
| pages | 4096 bytes each; page 0 = header page |
| page header | `u32@0` checksum; `u32@4` = page number (bits 0-19) \| type (bits 20-23) \| flags; `u64@8` dbtime |
| checksum | Fletcher-style over 16-bit LE words (`0xffff -> 0`), `s1*0xffff+s2`; 11584 / 11584 pages verify |
| page types | 0 header, 1 mapA, 2 mapB, 3 heap, 4 data, 5 lv, 6 idx, 7 notify, 8 bitmap, 9 lvmap |
| page map | page 1 (mapA) covers page numbers 2..0x402; mapB pages (2+) hold 0x5f7 each; 20-bit entries, 3 per qword from offset 0x10 |
| data page (type 4) | `u32@0x10>>20` A, `u32@0x14&0xfff` slot count B, `(u32@0x14>>12)&0xfff` C; slots at `0x1000 − k*4`; `A + sum(lengths) == C` |
| record header | `u16` column count (`& 0x7ff`), `u16` flags, null bitmap `ceil(cols/8)` (bit set = NULL), fixed-column data, var-column end-offset table (u16, bit15 = UTF-16), var data |
| `__SysObjects` | 38-column catalog; static descriptor table recovered (type, length, group mask, Column field offset) |

`wmdb.py` is a pure-Python (stdlib only) reader for the page layer:

```
python wmdb.py info    CurrentDatabase_400.wmdb   # header page fields
python wmdb.py verify  CurrentDatabase_400.wmdb   # checksum all pages
python wmdb.py pages   CurrentDatabase_400.wmdb   # page type histogram
python wmdb.py catalog CurrentDatabase_400.wmdb   # names found in the catalog pages (raw)
```

## Files

- `sqlce/sqlce_read.ps1` — read the db with the SQL CE 4.0 provider
- `sqlce/schema.md`, `sqlce/schema.json` — full schema dump (15 tables, 508 columns)
- `wmdb-format.md` — complete reverse-engineering write-up (page layout, code anchors, evidence)
- `wmdb.py` — page-level reader (info, verify, pages, catalog)
- `LICENSE` — MIT

## Notes

- No sample database is included; the file is a personal media library.
- WMP keeps the database open while running; copy it first (or open with `FileShare.ReadWrite`).
- Tested on Windows 11 x64 with `System.Data.SqlServerCe` 4.0.0.1 / server 4.0.8902.1.
- `wmdb.py` `catalog` prints raw names found in catalog pages — the exact catalog/page-level
  details are in `wmdb-format.md`; for real schema use `sqlce/schema.md`.
