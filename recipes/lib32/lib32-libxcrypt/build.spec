---
name: lib32-libxcrypt
version: 4.4.36
src: https://github.com/besser82/libxcrypt/releases/download/v{version}/libxcrypt-{version}.tar.xz
depends: [libxcrypt, lib32-glibc]
---
# Get Package

# Build

export CFLAGS+="-m32"
export CXXFLAGS+="-m32"
export PKG_CONFIG="i686-pc-linux-gnu-pkg-config"
./configure --prefix=/usr                \
            --enable-hashes=strong,glibc \
            --enable-obsolete-api=no \
            --disable-static             \
	    --libdir=/usr/lib32 \
            --disable-failure-tokens

make 

# Install

mkdir -p $PKG_DIR/usr/lib32
make DESTDIR=$PWD/DESTDIR install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
