---
name: expat
version: R_2_7_5
src: https://github.com/libexpat/libexpat/releases/download/{version}/expat-/g' | sed 's/_/\.2_7_5.tar.xz
depends: [glibc]
make_depends: [bash, binutils, coreutils, gawk, gcc, glibc, grep, make, sed]
---
PKG_VER_REFORMAT=$(echo $PKG_VER | sed 's/R_//g' | sed 's/_/\./g')

# Get Package

# Build

./configure --prefix=/usr    \
            --disable-static \
            --docdir=/usr/share/doc/expat-$PKG_VER

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
