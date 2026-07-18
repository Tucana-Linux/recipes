---
name: xapp
version: 2.8.4
src: https://github.com/linuxmint/xapp/archive/{version}.tar.gz
depends: [libdbusmenu, xorg, libgnomekbd, dbus]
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
