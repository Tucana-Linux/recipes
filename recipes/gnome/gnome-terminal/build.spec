---
name: gnome-terminal
version: 3.59.90
src: https://gitlab.gnome.org/GNOME/gnome-terminal/-/archive/{version}/gnome-terminal-{version}.tar.bz2
depends: [libhandy, dconf, gsettings-desktop-schemas, itstool, vte, pcre2]
---
# Get Package

# Build
mkdir build &&
cd    build &&

meson setup --prefix=/usr --buildtype=release .. && 

ninja

# Install
ninja install && DESTDIR=$PKG_DIR ninja install
