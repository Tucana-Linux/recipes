---
name: libutempter
version: 1.2.3-alt1
src: https://github.com/altlinux/libutempter/archive/refs/tags/{version}.tar.gz
depends: [glibc]
---
# Get Package

# Build

cd $PACKAGE

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
