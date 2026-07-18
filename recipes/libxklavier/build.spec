---
name: libxklavier
version: 5.4
src: https://people.freedesktop.org/~svu/libxklavier-{version}.tar.bz2
depends: [glib, iso-codes, libxml2, xorg-libs]
make_depends: [gobject-introspection]
---
# Get Package

# Build

./configure --prefix=/usr --disable-static

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
