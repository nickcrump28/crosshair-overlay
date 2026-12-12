#!/usr/bin/env python3
"""Builds symbols.bin: the app's function names and where they start, built into the exe.
When the app crashes it looks up the crash address here, so the report says *where* it
crashed in plain words (e.g. "while drawing the settings window (ui_paint)") instead of a number.
It lives in the resources, after the code, so its size never moves any code (build.sh links twice
and checks that).
It also builds lines.bin: which line of crosshair.c each piece of code came from, so a crash
report can say "crosshair.c line 4120". (Compact: address and line steps as varints.)
  make-symbols.py --placeholder      write empty tables
  make-symbols.py <unstripped.exe>   write the real tables (the exe must be built with -g)"""
import os, subprocess, sys
SIZE = 128 * 1024
here = os.path.dirname(os.path.abspath(__file__))
out = os.path.join(here, "symbols.bin")
body = b""
if len(sys.argv) > 1 and sys.argv[1] != "--placeholder":
    nm = subprocess.run(["x86_64-w64-mingw32-nm", "--defined-only", sys.argv[1]], capture_output=True, text=True, check=True).stdout
    syms = {}
    for line in nm.splitlines():
        p = line.split()
        if len(p) == 3 and p[1] in "tT" and not p[2].startswith("."):
            rva = int(p[0], 16) - 0x140000000
            if rva > 0:
                syms.setdefault(rva, p[2])
    lines = [f"{r:x} {n}\n" for r, n in sorted(syms.items())]
    body = "".join(lines).encode()
    if len(body) > SIZE:
        print("symbols.bin: too many symbols, keeping the app's own")
        lines = [l for l in lines if not l.split()[1].startswith(("_", "mingw", "__"))]
        body = "".join(lines).encode()[:SIZE]
with open(out, "wb") as f:
    f.write(body or b"\n")
print(f"symbols.bin: {body.count(b'\n')} functions")

def varint(n):
    b = bytearray()
    while True:
        x = n & 0x7F
        n >>= 7
        if n:
            b.append(x | 0x80)
        else:
            b.append(x)
            return b

lines = bytearray(b"LN1\n")
if len(sys.argv) > 1 and sys.argv[1] != "--placeholder":
    dump = subprocess.run(["x86_64-w64-mingw32-objdump", "--dwarf=decodedline", sys.argv[1]], capture_output=True, text=True, check=True).stdout
    rows = {}
    for l in dump.splitlines():
        p = l.split()
        if len(p) >= 3 and p[0] == "crosshair.c" and p[1].isdigit() and p[2].startswith("0x"):
            rows[int(p[2], 16) - 0x140000000] = int(p[1])
    pa = pl = 0
    n = 0
    for a, ln in sorted(rows.items()):
        if ln == pl and n:
            continue
        d = ln - pl
        lines += varint(a - pa) + varint((d << 1) ^ (d >> 63))
        pa, pl = a, ln
        n += 1
    print(f"lines.bin: {n} line steps, {len(lines) // 1024} KB")
with open(os.path.join(here, "lines.bin"), "wb") as f:
    f.write(bytes(lines))
