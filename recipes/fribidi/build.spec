---
name: fribidi
version: 1.0.16
src: https://github.com/fribidi/fribidi/releases/download/v{version}/fribidi-{version}.tar.xz
depends: [glibc]
---
# Get Package

# Build

mkdir build
cd build

meson --prefix=/usr --buildtype=release ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
