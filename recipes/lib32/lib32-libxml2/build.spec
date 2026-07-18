---
name: lib32-libxml2
version: 2.15.2
src: https://download.gnome.org/sources/libxml2/2.15/libxml2-{version}.tar.xz
depends: [lib32-readline, libxml2, lib32-glibc, lib32-zlib, lib32-icu, lib32-xz]
make_depends: [icu]
---
# Get Package

# Build
  export PKG_CONFIG=i686-pc-linux-gnu-pkg-config
./configure --prefix=/usr           \
            --sysconfdir=/etc       \
            --disable-static        \
            --with-history          \
	    --without-python \
            --libdir=/usr/lib32 \
	    --host=i686-pc-linux-gnu \

make 

# Install
mkdir -p $PKG_DIR/usr/lib32
make DESTDIR=$PWD/DESTDIR install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
