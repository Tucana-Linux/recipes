---
name: sysprof
version: 50.0
src: https://download.gnome.org/sources/sysprof/{major}/sysprof-{version}.tar.xz
depends: [libdex, libpanel, cairo, glib, graphene, gtk4, json-glib, libadwaita, libunwind, pango, polkit]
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
