---
name: python3-xapp
version: 2.4.2
src: https://github.com/linuxmint/python3-xapp/archive/{version}.tar.gz
depends: [xapp]
---
# Get Package

# Build

mkdir cbuild
cd cbuild

meson setup --prefix=/usr --buildtype=release

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
