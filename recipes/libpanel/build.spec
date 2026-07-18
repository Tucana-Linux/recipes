---
name: libpanel
version: 1.10.4
src: https://download.gnome.org/sources/libpanel/1.10/libpanel-{version}.tar.xz
depends: [cairo, glib, graphene, gtk4]
make_depends: [gi-docgen, gobject-introspection, vala]
---
# Get Package

# Build

mkdir build
cd build

meson setup --prefix=/usr --buildtype release ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
