---
name: libgee
version: 0.20.8
src: https://download.gnome.org/sources/libgee/0.20/libgee-{version}.tar.xz
depends: [gobject-introspection, vala, glib]
---
# Get Package

# Build

./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
