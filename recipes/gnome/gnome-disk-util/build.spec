---
name: gnome-disk-util
version: 46.1
src: https://download.gnome.org/sources/gnome-disk-utility/{major}/gnome-disk-utility-{version}.tar.xz
depends: [gnome-settings-daemon, itstool, libdvdread, libhandy, libpwquality, libsecret, udisks]
---
# Get Package

# Build

mkdir build &&
cd    build &&

meson setup --prefix=/usr --buildtype=release .. &&

ninja 

# Install
ninja install && DESTDIR=$PKG_DIR ninja install
