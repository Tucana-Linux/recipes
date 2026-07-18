---
name: gssdp
version: 1.6.4
src: https://download.gnome.org/sources/gssdp/1.6/gssdp-{version}.tar.xz
depends: [gcc, glib, libsoup3]
make_depends: [gtk4, gi-docgen, gobject-introspection, vala]
---
#TAG_OVERRIDE

# Get Package

# Build

mkdir build
cd build

meson setup --prefix=/usr --buildtype=release -Dmanpages=false ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
