---
name: gnome-menus
version: 3.38.1
src: https://download.gnome.org/sources/gnome-menus/3.38/gnome-menus-{version}.tar.xz
depends: [glib, gobject-introspection]
---
# Get Package

# Build

./configure --prefix=/usr \
            --sysconfdir=/etc \
            --disable-static

make 

# Install
make install
make DESTDIR=$PKG_DIR install

sudo
