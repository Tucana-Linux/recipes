---
name: libuninameslist
version: 20260107
src: https://github.com/fontforge/libuninameslist/releases/download/{version}/libuninameslist-dist-{version}.tar.gz
---
# Get Package

# Build
autoreconf -i
automake --foreign
./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
