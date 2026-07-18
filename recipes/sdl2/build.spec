---
name: sdl2
version: 2.32.10
src: https://www.libsdl.org/release/SDL2-{version}.tar.gz
depends: [libxkbcommon, wayland-protocols, xorg-libs, alsa-lib, nasm]
---
# Get Package

# Build

./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
rm -v $PKG_DIR/usr/lib/libSDL2*.a
sudo make install
