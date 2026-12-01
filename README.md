# Linux Desktop

A Windows-style desktop that boots real Linux inside a web page. It needs no install, so it works on a Chromebook.

Alpine Linux 3.21 (kernel 6.12, 32-bit) runs on [v86](https://github.com/copy/v86), an x86 emulator written in WebAssembly. The desktop around it is plain HTML and JavaScript.

## What's on the desktop

- **Terminal**: a real Bash shell. You are root, and Python 3, Git, `vi` and ripgrep are installed.
- **Files**: browse the Linux file system and create or delete files and folders.
- **Notepad**: open and save text files inside Linux. It can also run `.py` files with Python.
- **Calculator**
- **This PC**: system info and a Restart Linux button.
- **Real Linux**: how to turn on your Chromebook's built-in Linux, which runs at full speed.

Windows can be dragged, resized, minimized and maximized, and there's a taskbar and Start menu. On a phone, each window fills the screen.

## Run it

The page has to be served over HTTP. Opening `index.html` straight from disk won't work. Any static server does the job, for example:

```sh
python3 -m http.server 8000
# then open http://localhost:8000
```

You can also turn on **GitHub Pages** for this repo (Settings → Pages → deploy from the `main` branch, root folder) and open the link it gives you.

The first visit downloads about 33 MB. Boot takes about 10–20 seconds on a fast PC and 30 seconds to 2 minutes on a Chromebook.

## Limits

- There's no internet inside the VM, so `apk add` and `git clone` won't work.
- Nothing is saved: the system resets when you close the tab or restart it.
- It's emulated, so it's slower than real hardware. It's fine for learning the shell and running small scripts.

## How it works

- `index.html` contains everything: the desktop, the window manager, the apps and the Linux startup script (`<script id="initsh">`). At boot the page packs that script into the initramfs as `/init`.
- `image/kernel.zip` holds the BIOS files and the kernel. `image/rootfs.zip` holds an uncompressed initramfs, so the browser unzips it natively and the emulated CPU doesn't have to. This makes boot about 4× faster.
- The Terminal is on the first serial port. A hidden shell on the second serial port runs commands for Files, Notepad and This PC.
- `tools/build-image.sh` rebuilds the two zips.

## Credits and licenses

- [v86](https://github.com/copy/v86): BSD-2-Clause (`LICENSE-v86`)
- [xterm.js](https://xtermjs.org): MIT (`LICENSE-xterm`)
- The Alpine Linux image comes from the [external-sandbox-v86](https://github.com/prime-radiant-inc/external-sandbox-v86) package (Apache-2.0). The software it bundles is listed in `image/packages.txt`, with notices in `image/THIRD-PARTY-NOTICES.md` and license texts in `image/licenses/`.
