# wmdb — Windows Media Player 12 library database format

Reverse-engineering notes and a partial reader for the Windows Media Player 12 media
library database:

```
%LOCALAPPDATA%\Microsoft\Media Player\CurrentDatabase_400.wmdb
```

**Status: partial.** The container, checksum, page map, page types, the data-page slot
directory, the catalog column descriptor table and part of the row layout are verified
against a real file. A complete row decoder (fixed/variable column values for arbitrary
tables) is not finished yet.

The file is a **SQL Server Compact Edition (SSCE)** page store embedded in `wmp.dll`
(not ESE / Jet — `esentutl /mh` rejects it with Jet error -1206).

Full details, evidence and code anchors: [wmdb-format.md](wmdb-format.md).

Answer posted to Reverse Engineering Stack Exchange:
https://reverseengineering.stackexchange.com/a/33808

## Quick start

Copy the database while WMP is closed (or with `FileShare.ReadWrite`), then:

```
python wmdb.py info    CurrentDatabase_400.wmdb
python wmdb.py verify  CurrentDatabase_400.wmdb
python wmdb.py pages   CurrentDatabase_400.wmdb
python wmdb.py catalog CurrentDatabase_400.wmdb
```

`wmdb.py` is Python 3, standard library only.

## Verified findings (short list)

| Layer | Finding |
|---|---|
| pages | 4096 bytes each; page 0 = header page |
| page header | `u32@0` checksum; `u32@4` = page number (bits 0-19) \| type (bits 20-23) \| flags (24-31); `u64@8` dbtime |
| checksum | Fletcher-style over 16-bit LE words (fold to 16 bits, `0xffff -> 0`), `s1*0xffff+s2`; **11584 / 11584 pages** verify |
| page types | 0 header, 1 mapA, 2 mapB, 3 heap, 4 data, 5 lv, 6 idx, 7 notify, 8 bitmap, 9 lvmap |
| page map | page 1 (mapA) maps page numbers 2..0x402; mapB pages (2+) hold `0x5f7` each; 20-bit entries, 3 per qword from offset 0x10; **11392 / 11392 resolved pages** match their page header |
| data page (type 4) | `u32@0x10>>20` A, `u32@0x14&0xfff` slot count B, `(u32@0x14>>12)&0xfff` C; slot descriptors at `0x1000 − k*4` (offset 12 bits, length 12 bits, flags); `A + Σ(len) == C`; **1777 / 1777 data pages** pass |
| record header | `u16` = column count (`& 0x7ff`), `u16` flags, null bitmap `ceil(cols/8)` (bit set = NULL, mask `1 << (ord&7)`), fixed-column data, var-column end-offset table (u16, bit15 = wide text), var data |
| `__SysObjects` | 38 columns; static descriptor table (type, length, group mask, target Column field offset) recovered; column-ordinal order layout; 33 tables / 365 columns read from the catalog |
| sample | a MusicCore row decodes to title, file path, genre, artists, album, sort keys (see doc) |


## Direct read with SQL Server Compact 4.0 (verified)

The `.wmdb` also opens directly in the standard SQL Server Compact 4.0 ADO.NET provider
(`System.Data.SqlServerCe`) - no custom row decoder needed for data extraction:

- Get `System.Data.SqlServerCe.dll` + the native `sqlce*40.dll` files (NuGet package
  `Umbraco.SqlServerCE` 4.0.0.1: `lib/net472` + `runtimes/win-x64/native`).
- Use Windows PowerShell 5.1 (`.NET Framework`), not PowerShell 7.
- Connection string: `Data Source=<copy>.wmdb;Mode=Read Only;Temp File Directory=<dir>;`
  (`Mode=Read Only` fails without a temp path).
- `INFORMATION_SCHEMA.TABLES` lists 15 tables: `MusicCore`, `MusicExtended`, `PlaylistCore`,
  `PhotoCore`, `PhotoExtended`, `VideoCore`, `VideoExtended`, `RadioCore`, `UserCore`,
  `DeviceCore`, `DeviceMediaCore`, `DeviceShareCore`, `MetadataRequestCore`, `DeletedFilesCore`,
  `OtherCore`. `MusicCore` has 67 columns.
- Script: `sqlce/sqlce_read.ps1`.
- Schema dump (INFORMATION_SCHEMA.TABLES / COLUMNS / INDEXES): `sqlce/schema.md` (15 tables,
  508 columns) and `sqlce/schema.json`.

## Files

- `wmdb-format.md` — full write-up: evidence, layouts, code anchors, open questions.
- `wmdb.py` — reader: `info`, `verify`, `pages`, `catalog`; `Wmdb` class with
  `page(slot)`, `page_header(slot)`, `slot_descriptor(slot, k)`, `latest_copy(pageno)`,
  `resolve(pageno)`.

## Open questions

See "Open" at the end of `wmdb-format.md`. The main gaps:

- complete fixed-column layout (which table columns are fixed/variable and their sizes)
- record length field location
- idx (B-tree), lv (long values), bitmap and heap page layouts

## Data

No sample database is included — the file contains someone's personal media library.

## License

MIT (code and notes).
