---
name: dconf
version: 0.49.0
src: https://download.gnome.org/sources/dconf/0.49/dconf-{version}.tar.xz
depends: [vala, libxslt, gtk3, dbus, glib]
---
# Get Package

# Build

mkdir build &&
cd    build &&

meson setup --prefix=/usr --buildtype=release -Dbash_completion=false ..

ninja 

# Install
ninja install
DESTDIR=$PKG_DIR ninja install

sudo
