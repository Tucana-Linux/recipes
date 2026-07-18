---
name: patch
version: 2.8
src: https://gnu.mirror.constant.com/patch/patch-{version}.tar.xz
depends: [glibc]
make_depends: [bash, binutils, coreutils, gcc, glibc, grep, make, sed]
---
# Get Package

# Build

./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
