---
name: gnome-bluetooth
version: 47.1
src: https://download.gnome.org/sources/gnome-bluetooth/{major}/gnome-bluetooth-{version}.tar.xz
depends: [gtk3, gsound, itstool, libnotify, gobject-introspection, libadwaita, dbusmock, bluez, systemd]
patches:
  - https://www.linuxfromscratch.org/patches/blfs/svn/gnome-bluetooth-$PKG_VER-build_fix-1.patch
---
# Get Package

# Build
mkdir build &&
cd    build &&

meson setup --prefix=/usr --buildtype=release ..

ninja 

# Install
ninja install
DESTDIR=$PKG_DIR ninja install

sudo
