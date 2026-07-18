---
name: libspelling
version: 0.4.10
src: https://download.gnome.org/sources/libspelling/0.4/libspelling-{version}.tar.xz
depends: [enchant, glib, gtk4, gtksourceview, icu, pango]
make_depends: [gi-docgen, gobject-introspection, vala]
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
