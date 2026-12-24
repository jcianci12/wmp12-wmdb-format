#!/usr/bin/env python3
"""wmdb.py - partial reader for Windows Media Player 12 library database
(CurrentDatabase_400.wmdb / SQL CE 'SSCE' storage engine).

Verified structures only (see docs/research/wmp12-reverse/wmdb-format.md):
  page size 4096, page checksum, page header (page no + type),
  page number -> physical slot map (mapA / mapB pages),
  data page slot directory, catalog name extraction.

Usage:
  python wmdb.py info  <file>
  python wmdb.py verify <file>
  python wmdb.py pages <file>
  python wmdb.py catalog <file>
"""

import struct
import sys
from collections import Counter

PS = 4096
PAGE_TYPES = {
    0: "header",
    1: "mapA",
    2: "mapB",
    3: "heap",
    4: "data",
    5: "lv",
    6: "idx",
    7: "notify",
    8: "bitmap",
    9: "lvmap",
    10: "--",
    11: "--",
}


def u32(b, o):
    return struct.unpack_from("<I", b, o)[0]


def u64(b, o):
    return struct.unpack_from("<Q", b, o)[0]


def checksum(buf):
    """Port of FUN_1800634f0 (16-bit word Fletcher-style sum, 0xffff folded to 0)."""
    nwords = len(buf) // 2
    words = struct.unpack_from("<%dH" % nwords, buf, 0)
    s1 = s2 = 0
    i = 0
    limit = nwords - 16
    while i < limit:
        acc1, acc2 = s1, s2
        for k in range(i, i + 16):
            acc1 += words[k]
            acc2 += acc1
        s1 = (acc1 & 0xFFFF) + (acc1 >> 16)
        s2 = (acc2 & 0xFFFF) + (acc2 >> 16)
        i += 16
    while i < nwords:
        s1 += words[i]
        s2 += s1
        i += 1
    while s1 > 0xFFFF:
        s1 = (s1 & 0xFFFF) + (s1 >> 16)
    while s2 > 0xFFFF:
        s2 = (s2 & 0xFFFF) + (s2 >> 16)
    if s1 == 0xFFFF:
        s1 = 0
    if s2 == 0xFFFF:
        s2 = 0
    return s1 * 0xFFFF + s2


class Wmdb:
    def __init__(self, path):
        self.data = open(path, "rb").read()
        self.n = len(self.data) // PS

    def page(self, slot):
        return self.data[slot * PS : (slot + 1) * PS]

    def page_header(self, slot):
        b = self.page(slot)
        v = u32(b, 4)
        return v & 0xFFFFF, (v >> 20) & 0xF, v >> 24

    def slot_descriptor(self, slot, idx):
        """idx is 1-based (idx 1 == u32 at page end - 4). Returns (offset, length, flags)."""
        b = self.page(slot)
        v = u32(b, PS - idx * 4)
        return v & 0xFFF, (v >> 12) & 0xFFF, (v >> 24) & 0xFF

    def latest_copy(self, pageno):
        best = None
        for s in range(self.n):
            if self.page_header(s)[0] == pageno:
                best = s
        return best

    def map_entry(self, mapbuf, idx):
        w = u64(mapbuf, 0x10 + (idx // 3) * 8)
        return (w >> ((idx % 3) * 20)) & 0xFFFFF

    def resolve(self, pageno):
        """logical page number -> physical slot, via mapA (page 1) / mapB (page 2+)."""
        if pageno < 2:
            return None
        if pageno <= 0x402:
            s = self.latest_copy(1)
            return self.map_entry(self.page(s), pageno - 2) if s is not None else None
        mbno = (pageno - 0x403) // 0x5F7 + 2
        idx = (pageno - 0x403) % 0x5F7
        s = self.latest_copy(mbno)
        if s is None:
            return None
        return self.map_entry(self.page(s), idx)


def cmd_info(m, path):
    b = m.page(0)
    print(f"file: {path}")
    print(f"size: {len(m.data)} bytes = {m.n} pages of {PS}")
    bb = bytearray(b)
    stored = u32(bb, 0)
    struct.pack_into("<I", bb, 0, 0)
    print(f"header checksum: {stored:#010x} (calc {checksum(bytes(bb)):#010x})")
    print(f"header u32 @0x10 (must be 4000000): {u32(b, 0x10)}")
    print(f"header u32 @0x14: {u32(b, 0x14)}")
    print(f"header LCID      @0x28: {u32(b, 0x28):#x} ({u32(b, 0x28)})")
    print(
        f"header u32 @0x18: {u32(b, 0x18)}   @0x20: {u32(b, 0x20)}   @0x2c: {u32(b, 0x2C):#x}   @0x40: {u32(b, 0x40):#x}"
    )


def cmd_verify(m):
    ok = 0
    bad = []
    for s in range(m.n):
        b = bytearray(m.page(s))
        stored = u32(b, 0)
        struct.pack_into("<I", b, 0, 0)
        if checksum(bytes(b)) == stored:
            ok += 1
        else:
            bad.append(s)
    print(f"checksum ok {ok}/{m.n}; bad {len(bad)} {bad[:10]}")


def cmd_pages(m):
    c = Counter()
    for s in range(m.n):
        c[m.page_header(s)[1]] += 1
    print("page type counts (physical slots):")
    for t, n in sorted(c.items()):
        print(f"  {t:2d} {PAGE_TYPES.get(t, '?'):8s} {n}")


def cmd_catalog(m):
    """Catalog names: only data pages that hold __SysObjects rows (MusicCore/MusicExtended names)."""
    import re

    cat_pages = 0
    names = set()
    for s in range(m.n):
        if m.page_header(s)[1] != 4:
            continue
        b = m.page(s)
        if (
            b"__SysObjects" not in b
            and b"MusicCore" not in b
            and b"MusicExtended" not in b
        ):
            continue
        cat_pages += 1
        for mm in re.finditer(
            rb"[A-Za-z][A-Za-z0-9_]{0,40}\.[A-Za-z0-9_]{1,40}\x00", b
        ):
            names.add(mm.group()[:-1].decode("ascii"))
    cols = sorted(names)
    tables = sorted({x.split(".")[0] for x in cols})
    print(
        f"catalog-like data pages {cat_pages}; names {len(cols)}; table prefixes {len(tables)}"
    )
    print("tables:", ", ".join(tables))
    print(f"columns ({len(cols)}):")
    for i in range(0, len(cols), 4):
        print("  " + ", ".join(cols[i : i + 4]))


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    cmd, path = sys.argv[1], sys.argv[2]
    m = Wmdb(path)
    if cmd == "info":
        cmd_info(m, path)
    elif cmd == "verify":
        cmd_verify(m)
    elif cmd == "pages":
        cmd_pages(m)
    elif cmd == "catalog":
        cmd_catalog(m)
    else:
        print(__doc__)
