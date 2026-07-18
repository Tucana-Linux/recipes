---
name: glib
version: 2.88.0
src: https://download.gnome.org/sources/glib/2.88/glib-{version}.tar.xz
depends: [pcre]
make_depends: [python-packaging]
---
# Get Package

# Build
mkdir build
cd build

meson setup --prefix=/usr       \
      --buildtype=release \
      -Dman=true          \
      ..     

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
mkdir -p /pkgs/glib/usr/share/doc/glib &&
cp -r ../docs/reference/{gio,glib,gobject} /pkgs/glib/usr/share/doc/glib
