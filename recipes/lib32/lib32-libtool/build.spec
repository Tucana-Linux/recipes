---
name: lib32-libtool
version: 2.5.4
src: https://gnu.mirror.constant.com/libtool/libtool-{version}.tar.xz
depends: [libtool, lib32-glibc, lib32-libgcc]
make_depends: [bash, binutils, coreutils, diffutils, gawk, gcc, glibc, grep, make, sed, texinfo]
---
# Get Package

# Build
export CC="gcc -m32"
./configure \
    --host=i686-pc-linux-gnu \
    --prefix=/usr            \
    --libdir=/usr/lib32
	

make 

# Install
mkdir -p $PKG_DIR/usr/lib32
make DESTDIR=$PWD/DESTDIR install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
