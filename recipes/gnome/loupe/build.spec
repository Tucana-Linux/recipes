---
name: loupe
version: 50.0
src: https://download.gnome.org/sources/loupe/{major}/loupe-{version}.tar.xz
depends: [glycin, cairo, glib, graphene, gtk4, adwaita, libadwaita, libgweather]
make_depends: [rustc]
---
# Get Package

# Build

mkdir build &&
cd    build &&
meson setup --prefix=/usr --buildtype=release

ninja 

# Install
ninja install
DESTDIR=$PKG_DIR ninja install

sudo
