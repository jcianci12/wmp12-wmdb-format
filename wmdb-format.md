# WMP12 `.wmdb` database format — reverse-engineering findings

**Date:** 2026-12-24 · **Machine:** Windows 11, x64
**Target file:** `%LOCALAPPDATA%\Microsoft\Media Player\CurrentDatabase_400.wmdb`
(47,448,064 bytes = 11,584 pages of 4096 bytes; same file also `LocalMLS_*.wmdb`, `wmpfolders.wmdb`)
**Binary:** `C:\Windows\System32\wmp.dll` (10,620,928 bytes, SHA-256 `04859601…84EE1E`)
**Status:** the container format is reverse engineered (page header, checksum, page map, page
types, data-page slot directory, record layout, catalog descriptors). **Practical read: the
file opens directly with the SQL Server Compact 4.0 ADO.NET provider** — see Layer 8 at the
end (15 tables, 508 columns, plain SQL). Everything below was checked either by porting the
decompiled logic to Python and replaying it over the whole file, or by reading the data.

## Answer to "what is SQL CE / SSCE"

The `.wmdb` file is **not** a Microsoft ESE/Jet database (which is why `esentutl /mh` returns
Jet error -1206). It is a database written by **SQL Server Compact Edition** (SSCE) — the
small embedded SQL engine (SQL CE 3.5/4.0) whose storage engine is an ESE-derived, private
fork. Evidence inside `wmp.dll`:

| Evidence | Where |
|---|---|
| `strncmp("SSCE Database", page0+8, 0xd)` magic check | `FUN_180332280` (`0x180332280`) |
| store object named `Store::SqlCeTempFileName` | string `0x180843820` |
| heap/segment names `sqlce_se_mem`, `sqlce_se_mem_ext` | `FUN_180332280` |
| SQL CE engine classes in RTTI: `HeaderPage`, `DataPage`, `BtreePage`, `LvPage`, `MapAPage`, `MapBPage`, `TablePage`, `BitmapPage`, `Store`, `Table`, `Cursor`, `Record`, `Column` | `.rdata` type-name strings `0x1808e8580`–`0x1808e91d8` |
| SQL CE error numbers (0x80040e14, 0x80040e23, …) and `__SysObjects` / `__SysLocks` names | `FUN_18033fbfc`, `FUN_18033fbfc` etc. |

SQL CE is the engine Windows Media Player 11/12 uses for its media library index. The WMP
database is therefore an SSCE page store with WMP-specific tables (`MusicCore`,
`MusicExtended`, `Playcount`, `Playlist`, …) on top.

## Evidence method

Two full decompilation corpora of `wmp.dll` were already on the machine (2026-12-23):

- Ghidra 12.2: 33,014 `.c` files, `<work>\c\` (index `output\funcs.tsv`,
  string index `output\strings.tsv`; project `proj\WMP12`)
- zword 0.2.4 sweep: 34,522 rows, `<work>\zword\wmp12-full-sweep.tsv`

New helper used in this pass: `<work>\scripts\DumpVtable.java`
(lists `Class::vftable` entries from the Ghidra project).
Working copies and probe scripts: `<work>\wmdb-work\`
(`wmdb.py` is the reusable reader; the other `*.py` are one-off probes).

## Layer 1 — file = array of 4096-byte pages

`filesize % 4096 == 0` (11,584 pages). Every page starts with a 16-byte header (page 0 is the
header page, type 0; it uses the same 16-byte prefix layout).

### Page header (all pages)

| Offset | Size | Meaning | Evidence |
|---|---|---|---|
| `0x00` | u32 | **page checksum** (see below) | `FUN_18033a5ec`, `FUN_180331be8`, `FUN_180355fdc` verify `u32@0 == csum(page with u32@0 zeroed)` |
| `0x04` | u32 | bits 0-19 **page number**, bits 20-23 **page type**, bits 24-31 flags (0 in this file). Bit 30 set = page marked in-use by the engine (`page|0x40000000` in `FUN_180339120`) | `FUN_180053840`, `FUN_18033a5ec` (`>>0x14 & 0xf`, `& 0xfffff`), `FUN_180339120` |
| `0x08` | u64 | "dbtime" / update sequence (monotonic; 0x482 in the header page, small integers in data pages) | observed; written from page number → found in dumps |
| `0x10` | … | page-type specific payload | per type below |

### Checksum — exact algorithm (verified)

`FUN_1800634f0(buf, 0x1000)`: Fletcher-style sum over 16-bit little-endian words, with a
16-word unrolled loop that keeps the two accumulators folded to 16 bits, a final fold, and a
`0xffff → 0` substitution. Result is `s1 * 0xffff + s2` (s1 = running word sum, s2 = sum of s1).

```
s1 = s2 = 0
for each 16 words: acc1 += w; acc2 += acc1;  then s1 = fold16(acc1); s2 = fold16(acc2)
for remaining words: s1 += w; s2 += s1
fold s1, s2 to 16 bits; 0xffff -> 0;  return s1*0xffff + s2
```

Verification: ported 1:1 to Python (`wmdb-work/ckall.py`), **11584 / 11584 pages** match
`u32@0` (page with its own first dword zeroed as input). Time: 4.2 s.

## Layer 2 — page types

Type-name table at `0x1807df550` (UTF-16 strings, 48-byte stride of qwords, 11 entries; the
same table is used at `0x180843b98`/`0x180843bb0` as flag bytes):

| Nibble | Name | Count in our file (physical slots) |
|---|---|---|
| 0 | `header` | 2 (page 0 copies) |
| 1 | `mapA` | 7 |
| 2 | `mapB` | 26 |
| 3 | `heap` | 16 |
| 4 | `data` | 1777 |
| 5 | `lv` | 7997 |
| 6 | `idx` | 1751 |
| 7 | `notify` | 0 |
| 8 | `bitmap` | 8 |
| 9 | `lvmap` | 0 |
| 10, 11 | `--` | 0 |

`FUN_180339120` maps type → "page category": 0→0; {1,7}→7; {2,5,6,9}→9; {3,4,8}→8; else 13.

## Layer 3 — page number → physical slot (map pages)

Pages are **never overwritten in place**: an updated page is written to a new physical slot
and the page map is updated (this is why many page numbers appear at several slots). The file
is therefore logically a page-number space, with a map that resolves a page number to the
current slot.

- **mapA (page 1)** holds the map for page numbers `2 .. 0x402` (index = pagenum − 2).
- **mapB (page number ≥ 2)** each holds `0x5F7` (1527) page numbers:
  `mapB page number = 2 + (pagenum − 0x403) / 0x5F7`, `index = (pagenum − 0x403) % 0x5F7`.
- **Entry packing** (`FUN_180339adc`, `FUN_18033acd0`): entries are **20-bit values**, 3 per
  8-byte word starting at offset `0x10` of the map page:
  `word = u64(page, 0x10 + (index // 3) * 8); slot = (word >> ((index % 3) * 20)) & 0xFFFFF`.
- Page 0 = header page, page 1 = mapA (both fixed, `FUN_180339adc` special-cases pagenum 0/1).

Verification (`wmdb-work/maptest.py`): read the latest copy of mapA (slot 11582) and of every
mapB page (slots 11578–11577…), resolve all page numbers 2…12429, compare with the `pageno`
field in the resolved page header: **11,392 / 11,392 resolved pages match**; the remaining
1,036 page numbers have map entry 0 (page never allocated; 1,018 of them are also missing
from the file).

File tail observation: the last physical slots 11578…11583 hold the latest copies of pages
5,4,3,2,1,0 in order — a checkpoint generation written at the end of the file.

## Layer 4 — data page (type 4) layout + slot directory (verified)

From `FUN_1803490d0` (validator run for every type-4 page when read) and `FUN_180348070`:

| Field | Location | Meaning |
|---|---|---|
| `A` | `u32@0x10 >> 20` | used for offset of data region (0 in our file) |
| `B` | `u32@0x14 & 0xFFF` | **slot count** (0..1017) |
| `C` | `(u32@0x14 >> 12) & 0xFFF` | **end of slot data** (offset where the slot array area begins) |
| slot `k` (1-based) | `u32 @ 0x1000 − k*4`, k = 1..B | `offset = v & 0xFFF`; `length = (v >> 12) & 0xFFF`; `flags = v >> 24` (only `0x02` observed) |

Checks enforced by the validator (all pass on our file, **1777 / 1777** pages):
- `C ≥ A`
- `A + 0xFE8 ≥ C + B*4` (slot array must fit in the 4096-byte page: 0xFE8 = usable page bytes)
- each slot: `(v >> 24) & 0xFC == 0`, `(length + offset) ≤ 0xFE8 − B*4`
- `A + Σ(length of slots without flag bit 0x1000000) == C`

Slot offsets are contiguous from 0 and total `C`. Slot `k` holds **row `k` bytes** at
`page[offset .. offset+length)`.

## Layer 5 — row structure (second pass, 2026-12-24)

### Column-value getters (code)

`FUN_18002c620` (Record vtable[0]) is the generic column-value reader. Input: record object
`rec`, column descriptor `col`, output buffer. It:
1. `ord = col.u16[+0x0e]`, `n = rec.column_count()` (Record vtable[2] → `FUN_180056580`:
   `u16(rec.bytes[0]) & 0x7ff`).
2. **Null test**: `mask = DAT_18080d510[ord & 7]`; byte = `rec.bytes[rec.base + (ord>>3)]`.
   If `(byte & mask) == mask` the column **is NULL** → error 0x6270. (bit set = NULL.)
3. Dispatch on `col.u16[+0x48]` (column type) through the handler table `0x180775390`:

| type | handler | meaning |
|---|---|---|
| 8, 9, 11, 12 | `FUN_18003a820` | **variable-length** (string/blob) |
| 15 | `FUN_180360660` | 2-byte bit-like column (uses a bitmap at `rec.u16[+0x20]`) |
| other | `FUN_1803606c0` | **fixed-length** |

Fixed handler (`FUN_1803606c0`): `len = col.u16[+0x4a]`;
pointer = `rec.bytes + rec.base + rec.u16[+0x22] + col.u16[+0x60]`.

Variable handler (`FUN_18003a820`): `idx = col.u16[+0x60]`;
table = `u16[]` at `rec.bytes + rec.base + rec.u16[+0x24]`;
entry = `table[idx]`; **bit 15 of the entry = "wide (UTF-16) text"**, low 15 bits = end offset;
end of next entry (masked 0x7fff) gives this column's end; last column's end =
`(rec.u16[+0x40] − rec.u16[+0x30]) − rec.u16[+0x26]`;
pointer = `rec.bytes + rec.base + rec.u16[+0x26] + start`.

### Concrete record layout (verified on a real MusicCore/Track row, page 16 slot 2)

`page 16` (page number 1261, type 4) slot 2 = 743 bytes at offset 70. Decoded:

| Offset in slot | Bytes | Meaning |
|---|---|---|
| `0x18` | 4 | **fragment pointer** (0 = whole row in this slot; else next page = v>>12, slot = v&0xFFF) |
| `0x1c` | 2 | `0x0043` → **column count = 67** (`& 0x7ff`) |
| `0x1e` | 2 | `0x0000` |
| `0x20` | 9 | **null bitmap** (`ceil(67/8)` bytes: `c0 08 04 07 05 48 00 06 f8`) |
| `0x29…` | 267 | fixed-length column data (starts right after the null bitmap) |
| `0x134` | 40 | **var-column end-offset table**: 20 × u16 (bit15 = UTF-16), cumulative ends |
| `0x15c` | 404 | **variable-length column data** |

Decoded var columns (20 entries) for this row — this is a real track:

```
[ 0] "Teenage Crime (radio edit)"        [10] "Teenage Crime"   (album)
[ 1] ""                                   [11] "Adrian Lux"      (album artist)
[ 2] "<MUSIC_ROOT>\Adrian Lux\Teenage Crime\01 Teenage Crime (radio edit).mp3"
[ 3] "mp3"                                [12] "Teenage Crime*;*Adrian Lux"
[ 4] "mp3"                                [13] "Adrian Lux"
[ 5] ""                                   [14] ""
[ 6] ""                                   [15] ""
[ 7] "Adrian Lux, Adrian Lux, Roger Hynne & Roger Hynne"   (artist)
[ 8] "Dance"                              [16] "Adrian LuxTeenage Crime001"   (sort key)
[ 9] "Adrian Lux"                         [17] "DanceAdrian LuxTeenage Crime001"
                                           [18] "Teenage Crime (radio edit)Adrian LuxTeenage Crime001"
                                           [19] "Adrian LuxAdrian LuxTeenage …" (cut)
```

The catalog rows on pages 10 / 25 (`__SysObjects`) use the same header: `0x26` (= 38) at
payload start → **__SysObjects has 38 columns**; MusicCore rows carry `0x43` (= 67) →
**MusicCore has 67 columns** (the 74 `Track.*` names in the catalog belong to two tables:
MusicCore + MusicExtended).

Note: the var-column table of page 16 slot 2 has its last end at payload-relative `0x194`
which runs 9 bytes past the slot end (the 9 bytes `Crime001\0` sit at the start of slot 3).
So at least in this table a record's declared var data can spill into the next slot bytes;
still open whether the slot boundary is exact or the record is "read through" the next slot.

## Layer 5 (original notes) — row structure (first pass)

From `FUN_1803656b0` / `FUN_180365510` (row reader) and observation on page 10 (`__SysObjects`):

- Row start = page + slot offset.
- **Leading variable area (0x18 = 24 bytes in every __SysObjects row seen)** then
  **u32 fragment pointer** at `row + 0x18`, then **payload** at `row + 0x1c`:
  - fragment pointer == 0 → whole row in this slot, payload length = `slot_len − 4`.
  - fragment pointer != 0 → next fragment: `next_page = v >> 12`, `next_slot = v & 0xFFF`.
    Row data of a fragment = `slot_len − 4` bytes. (Reader loops until pointer == 0;
    15,379 single-fragment rows vs 2,055 chained fragments across the data pages.)
- The 24-byte leading area carries the **object name strings** and is **shared with the
  previous row's bytes** (prefix compression). Example: row `Track.Title` stores
  `MusicCore\0Track.Title\0`; the next row (`Track.TrackNumber`) starts with `cCore\0Track.TrackNumber\0`
  — its name is completed from the previous row's bytes (`Musi` at the end of the previous row + `cCore`).
  So the strings are not self-contained per row: a decoder must maintain the previous row's
  text as prefix context.
- Payload (from +0x1c) starts with `26 00 00 00 80 1f 40 ff ff 30 00 04 …` in the catalog
  rows and contains the column ordinal (2-byte, ascending per row: 1,2,3,4,5,7…) and
  type/width-like fields. Exact fixed/variable column layout inside the payload is **not yet
  fully decoded** — see Open.

## Layer 5b — `__SysObjects` column descriptors + Column object mapping (2026-12-24)

Hard-coded descriptor table for the catalog table `__SysObjects`:

- Pointer array at `0x1808d6900` (38 qwords), count `DAT_1808efda4 = 0x26` (38)
  (`FUN_180025f00` builds it; `FUN_180025f00` also computes per-descriptor `+0x60`).
- Descriptor fields: `+0x48` u16 type, `+0x4a` u16 fixed length, `+0x58` u16 **group mask**,
  `+0x5c` u32 **target offset into the Column object**, `+0x60` u16 assigned offset/index.
- Type flags table `0x18080d460` (16 bytes): `02 02 02 02 02 02 02 06 01 09 06 01 09 02 02 00`
  → bit0 = variable-length for types 8, 9, 11, 12; type 0xf = "bit" column.

Groups (`+0x58`): cols 1-7 → `0xff`; cols 8-13 → `0x01`; cols 14-24 → `0x04`;
cols 25-30 → `0x02`; cols 31-38 → `0x08`.
A "kind" value (Column object `+0x0c`) selects which groups are read in `FUN_18002c230`:
condition `(group & kind) == kind`. For a **column definition row** (kind = 0x04):
groups `0xff` and `0x04` apply → columns 1-7 and 14-24 are non-null in our page-10 rows
(exactly what the null bitmap shows).

`FUN_18002c230` (Column vtable `+0x08` initializer): for each descriptor i (0-based) it reads
`__SysObjects` column i (via record vtable `+0x88`) into the Column object at `desc.target`;
`type == 0xf` columns go to a separate bitmap buffer, types with flag bit3 (9, 12) are skipped.

Decoded catalog row example (page 10 slot 3 = column `Track.Key`):
- `+0x00` u16 0x26 = 38 columns; `+0x04` 5-byte null bitmap `80 1f 40 ff ff`
  (NULL = cols 8-13, 23, 25-38 → 21 nulls; 17 non-null)
- fixed columns (packed, null columns skipped), cursor after fixed data = 45:
  - col 1 (u16) = 0x30, col 4 (u16) = 4, col 5 (u64, high dword = 4), **col 6 (u16) = ordinal**
    (+0x0e), col 7 (u32) = `0x00020040` (low u16 0x40 = 64, high u16 = ordinal+1),
    col 22 (u16) = 0x0d, col 24 (u16) = 0x08
  - col 14 (type +0x48) and col 15 (len +0x4a) are 0 in these rows
- the var-column table for the row sits at the end of the previous row's bytes: for slot 3 it is
  `14 00 14 00` + `"MusicCore\0Track.Key\0"` (20 bytes) — i.e. the row's var data is
  stored immediately before the next record's header, not inside its own payload.
  (Same pattern on page 16 where the var strings "Teenage Crime…" live at the end of the record.)

Record boundary observation for page 10: record k payload starts at `slot_k.offset + 0x1c`; the
var table + var data of record k appear right after its payload and can spill into the next
slot's leading bytes; the 4-byte dword at `+0x18` before each count is zero on both pages.

## Layer 6 — content (works today)

Catalog: data pages holding `__SysObjects` rows (16 pages, detected by `MusicCore` /
`MusicExtended` / `__SysObjects` text) give **33 tables** and **365 columns**:

```
Album, Artist, CameraManufacturer, CameraModel, Category, Composer, Conductor, DeletedFiles,
Device, DeviceMedia, DeviceParams, DeviceShare, Director, DisplayArtist, ExcludedExceptionFolders,
ExcludedFolders, Files, Genre, Language, Libraries, MetadataRequest, MonitoredFolders, Other,
Photo, Playcount, Playlist, Producer, Publisher, Radio, Track, User, Video, Writer
```

(with `Track.*` alone = 74 columns: `Track.Title`, `Track.FileUrl`, `Track.Duration`,
`Track.WMContentId`, …). Library content is present in clear text, e.g. in LV/data pages:
`Adrian Lux — Teenage Crime (radio edit)` + `<MUSIC_ROOT>\Adrian Lux\Teenage Crime\01 Teenage Crime (radio edit).mp3`
+ `mp3` + artist strings. Counts: `.mp3` 25,353, `.m4a` 1,340, `.flac` 220, `.wma` 31.

## Reusable reader

`wmdb.py (this repo)`

```
python wmdb.py info    <file>   # header page fields + checksum recompute
python wmdb.py verify  <file>   # checksum all pages
python wmdb.py pages   <file>   # page type histogram
python wmdb.py catalog <file>   # tables + columns from __SysObjects data pages
```

`Wmdb` class also exposes `page(slot)`, `page_header(slot)`, `slot_descriptor(slot, k)`,
`latest_copy(pageno)`, `resolve(pageno)` (page number → slot via map pages).

## Header page (page 0) fields found so far

| Offset | Value in our file | Notes |
|---|---|---|
| `0x00` | checksum | verified |
| `0x04` | 0 | pageno 0, type 0 |
| `0x08` | 0x482 (1154) | page dbtime, grows between copies (0x435 earlier) |
| `0x10` | 4000000 (`0x3d0900`) | checked by `FUN_180333bac`: header is rejected unless == 4000000 |
| `0x14` | 1 | compared against store parameter `*(param+0x68)` |
| `0x18` | 1346 | copied into store object |
| `0x20` | 1 | copied into store object |
| `0x28` | 0x0C09 (3081) | **LCID** — validated with `IsValidLocale()`, en-AU |
| `0x2C` | 0x43 (67) | copied into store object |
| `0x30` | 4 | — |
| `0x38` | 0 | u16 flags (`(fl & 1)` etc. checks) |
| `0x40` | 0xFFF | — |
| `0x44` | 0x24A (586) | — |
| `0x208…` | counters/GUID | copied to store+0x2910 by `FUN_180332280` |
| `0x248` | 0x2ad49 | — |
| `0x24c` | 0x553d | — |

Note: the first 4 bytes are a checksum, so the "header magic" recorded earlier
(`01 13 45 49 …`) was only that generation's checksum value — there is no fixed 4-byte magic.

## Code anchors (wmp.dll, image base 0x180000000)

| RVA | What |
|---|---|
| `0x1800634f0` | page checksum |
| `0x1803308fc` | read page (with optional decompression step at +0x7a0) |
| `0x180332280` | open DB: read page 0, verify checksum, parse header |
| `0x180332aa4` | `Store::_OpenPageFile` (mutexes, file open) |
| `0x180333bac` | header version check (must be 4000000) |
| `0x18033a5ec` | page read + verify (checksum, pageno, type), dispatch type 6 → `0x180352e80`, type 4 → `0x1803490d0` |
| `0x1803490d0` | data page validator (slot directory) |
| `0x180339adc` | page number → slot via mapA/mapB |
| `0x18033acd0` | map update on page move |
| `0x1803656b0` / `0x180365510` | row (fragment chain) reader |
| `0x180353cd0` | append row fragment to buffer |
| `0x18002c620` | Record vtable[0]: read one column value (null test + type dispatch) |
| `0x180056580` | Record vtable[2]: column count = `u16(rec[0]) & 0x7ff` |
| `0x18003a820` | var-length column handler (end-offset table, bit15 = wide text) |
| `0x1803606c0` | fixed-length column handler |
| `0x180360660` | bit-type column handler (`rec.u16[+0x20]` bitmap) |
| `0x180775390` | column-type → handler table |
| `0x18080d510` | null-bitmap bit mask table (8 bytes) |
| `0x1807df550` | page-type name table |
| `0x1808e8580`… | RTTI class names of the engine |

## Open (next session)

1. **Row column layout**: header + null bitmap + var-offset table are decoded (see Layer 5
   second pass). Still open: the **fixed-column area** (order/length of fixed columns comes from
   the table metadata, not from the row), the exact **record length** field, and the 9-byte
   spill of var data past the slot end seen on page 16.
2. **Prefix-compression semantics** of the 24-byte leading area (how much is inherited from
   the previous row, and where the split length is stored).
3. **idx (type 6) page / B-tree** layout (`FUN_180352e80`, 8 KB) — needed for index-driven
   lookups; not needed for a linear scan of data pages.
4. **lv (type 5) / lvmap** long-value layout (7997 pages — album art, long text).
5. **bitmap** (type 8) and **heap** (type 3) pages.
6. Write a full row → (column, value) decoder and dump the Track rows to compare against
   the WMP COM API export (both read the same `E:\Media\music` library).

## Layer 8 - direct read with the SQL CE 4.0 provider (verified 2026-12-24)

The `.wmdb` opens directly in the standard **SQL Server Compact 4.0** ADO.NET provider
(`System.Data.SqlServerCe`, assembly 4.0.0.1 / runtime 4.0.8902.1). No custom row decoder needed
for data extraction.

How it was run (Windows PowerShell 5.1, .NET Framework):
- NuGet `Umbraco.SqlServerCE` 4.0.0.1 carries `lib/net472/System.Data.SqlServerCe.dll` and
  native `runtimes/win-x64/native/*.dll` (`sqlceme40`, `sqlcese40`, `sqlceca40`, `sqlceqp40`,
  `sqlcecompact40`, `sqlceer40EN` + VC90 CRT). Copy both next to each other.
- Connection string: `Data Source=<copy>.wmdb;Mode=Read Only;Temp File Directory=<dir>;`
  (read-only mode fails without a temp path: "Opening a database as read-only requires a temp path").
- `Open()` succeeded; `INFORMATION_SCHEMA.TABLES` = **15 tables**.

Tables (15): `DeletedFilesCore`, `DeviceCore`, `DeviceMediaCore`, `DeviceShareCore`,
`MetadataRequestCore`, `MusicCore`, `MusicExtended`, `OtherCore`, `PhotoCore`, `PhotoExtended`,
`PlaylistCore`, `RadioCore`, `UserCore`, `VideoCore`, `VideoExtended`.

Row counts on the 47 MB sample: MusicCore 6903, MusicExtended 6903, PlaylistCore 13,
PhotoCore 231, VideoCore 9, UserCore 1, DeviceCore 2, RadioCore 0.

`MusicCore` has **67 columns** (matches the record header count 0x43) - e.g.
`Track.Title nvarchar(4000)`, `Track.FileUrl nvarchar(4000)`, `Track.FileUrlExText ntext`,
`Track.Duration ulong`, `Track.YearReleased ulong`, `Track.FileSize ubigint`,
`Track.AudioFormat uniqueidentifier`, `Artist.Name nvarchar(4000)`, `Album.Title nvarchar(4000)`,
`User.Rating ulong`, `User.Playcount.Total ulong`, `Track.HasHMEACL bit`, ...
(see `INFORMATION_SCHEMA.COLUMNS`).

Sample query (MusicCore, ordered by title):
`Song for Sendai (original mix)` | path | The Thrillseekers | A State of Trance Radio Top 15: May 2011
`Take on Me` | path | a-ha | Revolutions in Sound ... | `Input` | path | A.L.I.S.O.N | Signal Flow

Note / correction to Layer 6: the "table prefixes" listed there (Album, Artist, Genre, ...) are
**column-name prefixes** (`Album.Title`, `Artist.Name`, ...), not tables - the real tables are the
15 `*Core` / `*Extended` tables above.

Script kept at `sqlce/sqlce_read.ps1` (this repo).
