---
name: epiphany
version: 50.3
src: https://download.gnome.org/sources/epiphany/{major}/epiphany-{version}.tar.xz
depends: [gcr, gnome-desktop, iso-codes, json-glib, libnotify, libportal, nettle, webkitgtk, libhandy, libdazzle, libhandy, appstream-glib, gnome-keyring]
make_depends: [blueprint-compiler]
---
# Get Package

# Build

mkdir build &&
cd    build &&

meson --prefix=/usr --buildtype=release ..

ninja 

# Install
ninja install
DESTDIR=$PKG_DIR ninja install

sudo
