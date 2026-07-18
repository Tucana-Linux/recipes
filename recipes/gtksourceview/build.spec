---
name: gtksourceview
version: 5.20.0
src: https://download.gnome.org/sources/gtksourceview/5.20/gtksourceview-{version}.tar.xz
depends: [gtk4, pcre2, libxml2, vala]
---
# Get Package

# Build

mkdir build &&
cd    build &&

meson --prefix=/usr --buildtype=release .. &&

ninja 

# Install
ninja install && DESTDIR=$PKG_DIR ninja install
