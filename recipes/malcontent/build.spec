---
name: malcontent
version: 0.11.0-4
src: https://salsa.debian.org/freedesktop-team/malcontent/-/archive/debian/{version}/malcontent-debian-{version}.tar.gz
depends: [glibc]
---
# Get Package

# Build

mkdir build
cd build

meson setup --prefix=/usr --buildtype=release ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
