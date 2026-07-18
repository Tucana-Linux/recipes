---
name: lib32-check
version: 0.15.2
src: https://github.com/libcheck/check/releases/download/{version}/check-{version}.tar.gz
depends: [lib32-glibc, check]
make_depends: [gawk, gcc, grep, make, sed, texinfo]
---
# Get Package

# Build
export CFLAGS+="-m32" 
export CXXFLAGS+="-m32"
export PKG_CONFIG="i686-pc-linux-gnu-pkg-config"

./configure --prefix=/usr --disable-static --libdir=/usr/lib32

make 

# Install
mkdir -p $PKG_DIR/usr/lib32
make DESTDIR=$PWD/DESTDIR install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
