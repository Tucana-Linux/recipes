---
name: lib32-libffi
version: 3.5.2
src: https://github.com/libffi/libffi/releases/download/v{version}/libffi-{version}.tar.gz
depends: [libffi, lib32-glibc]
make_depends: [bash, binutils, coreutils, gcc, glibc, make, sed]
---
# Get Package

# Build

# Core 2 Compatibility , if you have a problem with this, consider if your system is even capable of running Tucana then open a github issue with your situation
export CC="gcc -m32" CXX="g++ -m32"
./configure --prefix=/usr          \
            --disable-static       \
            --with-gcc-arch=i686 \
            --disable-exec-static-tramp \
	    --host=i686-pc-linux-gnu \
	    --libdir=/usr/lib32 

make 

# Install

mkdir -p $PKG_DIR/usr/lib32
make DESTDIR=$PWD/DESTDIR install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
