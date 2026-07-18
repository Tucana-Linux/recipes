---
name: lib32-lm-sensors
version: 3-6-0
src: https://github.com/lm-sensors/lm-sensors/archive/V{version}/lm-sensors-{version}.tar.gz
depends: [lm-sensors, lib32-glibc]
---
# Get Package

# Build

export CC="gcc -m32" 
export CXX="g++ -m32"
export PKG_CONFIG="i686-pc-linux-gnu-pkg-config"

make PREFIX=/usr        \
     BUILD_STATIC_LIB=0 \
     MANDIR=/usr/share/man LIBDIR=/usr/lib32 

# Install
mkdir -p $PKG_DIR/usr/lib32
make PREFIX=/usr        \
     BUILD_STATIC_LIB=0 \
     MANDIR=/usr/share/man \
     LIBDIR=/usr/lib32 \
     DESTDIR=$PWD/DESTDIR \
     install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
