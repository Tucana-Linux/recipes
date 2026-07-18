---
name: gnome-user-docs
version: 50.0
src: https://download.gnome.org/sources/gnome-user-docs/{major}/gnome-user-docs-{version}.tar.xz
depends: [itstool, libxml2]
---
# Get Package

# Build

./configure --prefix=/usr &&
make 

# Install
make install
make DESTDIR=$PKG_DIR install
