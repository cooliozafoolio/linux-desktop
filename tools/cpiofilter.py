import sys, re
src, dst = sys.argv[1], sys.argv[2]
drop = re.compile(r'^(\./)?usr/lib/python3\.12/(ensurepip|lib2to3|turtledemo|idlelib|tkinter|test|pydoc_data)(/|$)')
buf = open(src, 'rb').read(); p = 0; out = bytearray(); dropped = 0
while p < len(buf):
    if buf[p:p+6] != b'070701':
        p += 1; continue  # skip padding between concatenated archives
    f = [int(buf[p+6+8*k:p+14+8*k], 16) for k in range(13)]
    ns, fs = f[11], f[6]
    name = buf[p+110:p+110+ns-1].decode(errors='replace')
    q = p + 110 + ns; q += (4 - q % 4) % 4; e = q + fs; e += (4 - e % 4) % 4
    if drop.match(name): dropped += fs
    else:
        out += buf[p:e]
    p = e
open(dst, 'wb').write(out); print('dropped MB', dropped / 1e6, 'new size', len(out) / 1e6)
