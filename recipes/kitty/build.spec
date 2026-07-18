---
name: kitty
version: 0.46.2
src: https://github.com/kovidgoyal/kitty/releases/download/v{version}/kitty-{version}.tar.xz
depends: [xxhash, librsync, xorg, freetype2, wayland]
make_depends: [simde, go, ttf-nerd-fonts-symbols]
---
#NLFS

# Get Package
go env -w GO111MODULE=on

# Build

python3 setup.py build

make 

# Install
python3 setup.py linux-package
mkdir -p $PKG_DIR/usr
