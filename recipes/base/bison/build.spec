---
name: bison
version: 3.8.2
src: https://gnu.mirror.constant.com/bison/bison-{version}.tar.xz
depends: [glibc]
make_depends: [bash, binutils, coreutils, gcc, gettext, glibc, grep, m4, make, perl, sed]
---
# Get Package

# Build

./configure --prefix=/usr --docdir=/usr/share/doc/bison-$PKG_VER

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
