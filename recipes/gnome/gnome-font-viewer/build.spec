---
name: gnome-font-viewer
version: 50.0
src: https://download.gnome.org/sources/gnome-font-viewer/{major}/gnome-font-viewer-{version}.tar.xz
depends: [cairo, fontconfig, glib, harfbuzz, libadwaita, pango, fribidi]
---
# Get Package

# Build

mkdir build &&
cd    build &&

meson setup --prefix=/usr --buildtype=release ..

ninja

# Install
ninja install && DESTDIR=$PKG_DIR ninja install
