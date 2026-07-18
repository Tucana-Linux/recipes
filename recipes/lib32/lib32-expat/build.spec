---
name: lib32-expat
version: R_2_7_5
src: https://github.com/libexpat/libexpat/releases/download/{version}/expat-/g' | sed 's/_/\.2_7_5.tar.xz
depends: [expat, lib32-glibc]
make_depends: [bash, binutils, coreutils, gawk, gcc, glibc, grep, make, sed]
---
PKG_VER_REFORMAT=$(echo $PKG_VER | sed 's/R_//g' | sed 's/_/\./g')

# Get Package

# Build
export CC="gcc -m32"
./configure --prefix=/usr    \
            --disable-static \
            --docdir=/usr/share/doc/expat-$PKG_VER \
	    --libdir=/usr/lib32 \
	    --host=i686-pc-linux-gnu

make 

# Install

mkdir -p $PKG_DIR/usr/lib32
make DESTDIR=$PWD/DESTDIR install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
