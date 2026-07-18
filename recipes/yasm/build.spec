---
name: yasm
version: 1.3.0
src: https://www.tortall.net/projects/yasm/releases/yasm-{version}.tar.gz
depends: [glibc]
---
# Get Package

# Build

sed -i 's#) ytasm.*#)#' Makefile.in &&

./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
