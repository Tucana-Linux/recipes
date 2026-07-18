---
name: libnl
version: 3_12_0
src: https://github.com/thom311/libnl/releases/download/libnl{version}/libnl-3\.12\.0.tar.gz
---
PKG_VER_REFORMAT=$(echo $PKG_VER | sed 's/_/\./g')

# Get Package

# Build

./configure --prefix=/usr     \
            --sysconfdir=/etc \
            --disable-static 

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
