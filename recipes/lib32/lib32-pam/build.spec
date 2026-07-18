---
name: lib32-pam
version: 1.7.2
src: https://github.com/linux-pam/linux-pam/releases/download/v{version}/Linux-PAM-{version}.tar.xz
depends: [lib32-libxcrypt, lib32-glibc, pam]
---
# This package does not get installed 
 

# Get Package

export CFLAGS+="-m32"
export CXXFLAGS+="-m32"
export PKG_CONFIG="i686-pc-linux-gnu-pkg-config"

# Build
mkdir build
cd build
meson setup ..        \
  --prefix=/usr       \
  --buildtype=release \
  --libdir=/usr/lib32

ninja

# Install
mkdir -p $PKG_DIR/usr/lib32
DESTDIR=$PWD/DESTDIR ninja install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
