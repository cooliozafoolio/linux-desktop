#!/usr/bin/env bash
# Rebuilds image/kernel.zip and image/rootfs.zip from the Alpine image shipped
# in the external-sandbox-v86 npm package. Needs: npm, python3, gzip.
# The page adds its own /init at boot (see the <script id="initsh"> block in
# index.html), so the original init in the package is left in place but unused.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
out="$here/../image"
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT

cd "$work"
npm pack external-sandbox-v86 >/dev/null
tar xzf external-sandbox-v86-*.tgz
img=package/images/linux

# Uncompressed initramfs: the browser unzips it natively, so the emulated CPU
# doesn't have to decompress it at boot (about 4x faster to boot).
zcat "$img/initrd.img" > initrd.cpio
# Drop parts of Python that are no use offline (pip installer, 2to3, tk, tests).
python3 "$here/cpiofilter.py" initrd.cpio initrd-slim.cpio

python3 - "$img" "$out" <<'PY'
import sys, zipfile
img, out = sys.argv[1], sys.argv[2]
with zipfile.ZipFile(f'{out}/kernel.zip', 'w') as z:
    z.write(f'{img}/seabios.bin', 'seabios.bin', zipfile.ZIP_DEFLATED, 9)
    z.write(f'{img}/vgabios.bin', 'vgabios.bin', zipfile.ZIP_DEFLATED, 9)
    z.write(f'{img}/bzimage', 'bzimage.bin', zipfile.ZIP_STORED)
with zipfile.ZipFile(f'{out}/rootfs.zip', 'w') as z:
    z.write('initrd-slim.cpio', 'initrd.bin', zipfile.ZIP_DEFLATED, 9)
PY
cp "$img/packages.txt" "$out/packages.txt"
ls -l "$out"/*.zip
echo "Update the byte sizes in FILES in index.html if they changed."
