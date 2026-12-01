#!/usr/bin/env python3
"""Writes image/offline/*.js: the Linux files as base64 script chunks, so the
page also works when index.html is opened directly from disk (file://),
where browsers block fetch(). Chunk counts must match FILES in index.html."""
import base64, os
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
out = os.path.join(root, 'image', 'offline'); os.makedirs(out, exist_ok=True)
CHUNK = 4 * 1024 * 1024
for name, path in [('v86.wasm', 'v86.wasm'), ('kernel.zip', 'image/kernel.zip'), ('rootfs.zip', 'image/rootfs.zip')]:
    data = open(os.path.join(root, path), 'rb').read()
    n = 0
    for i in range(0, len(data), CHUNK):
        b64 = base64.b64encode(data[i:i + CHUNK]).decode()
        with open(os.path.join(out, f'{name}.{n}.js'), 'w') as f:
            f.write(f'(window.LINUX_DATA=window.LINUX_DATA||{{}})["{name}.{n}"]="{b64}";\n')
        n += 1
    print(name, 'chunks:', n)
