---
name: clutter-gtk
version: 1.8.4
src: https://download.gnome.org/sources/clutter-gtk/1.8/clutter-gtk-{version}.tar.xz
depends: [clutter, gtk3]
---
# Get Package

# Build

./configure --prefix=/usr 
make 

# Install
make install && DESTDIR=$PKG_DIR make install
