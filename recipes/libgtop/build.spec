---
name: libgtop
version: 2.41.3
src: https://download.gnome.org/sources/libgtop/2.41/libgtop-{version}.tar.xz
depends: [glib, xorg-libs, gobject-introspection]
---
# Get Package

# Build

./configure --prefix=/usr --disable-static

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
