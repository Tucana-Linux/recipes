---
name: xapian-core
version: 1.4.11
src: https://oligarchy.co.uk/xapian/{version}/xapian-core-{version}.tar.xz
depends: [bash, util-linux, zlib]
---
# Get Package

# Build

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
