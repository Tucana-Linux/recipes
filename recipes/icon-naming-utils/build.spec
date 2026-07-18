---
name: icon-naming-utils
version: 0.8.90
src: https://tango.freedesktop.org/releases/icon-naming-utils-{version}.tar.bz2
depends: [perl-xml-simple]
make_depends: [perl-xml-simple]
---
# Get Package

# Build

./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
