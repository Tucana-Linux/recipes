---
name: libass
version: 0.17.4
src: https://github.com/libass/libass/releases/download/{version}/libass-{version}.tar.xz
depends: [freetype2, fribidi, nasm, fontconfig]
---
# Get Package

# Build

./configure --prefix=/usr --disable-static

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
