---
name: lib32-openldap
version: 2.6.13
src: https://www.openldap.org/software/download/OpenLDAP/openldap-release/openldap-{version}.tgz
depends: [lib32-glibc, lib32-pam, openldap-client]
patches:
  - openldap-$PKG_VER-consolidated-1.patch
---
# Lib32 doesn't need the server
# Get Package

export CFLAGS+="-m32" 
export CXXFLAGS+="-m32"
export PKG_CONFIG="i686-pc-linux-gnu-pkg-config"

# Build
autoconf

./configure --prefix=/usr     \
            --sysconfdir=/etc \
            --disable-static  \
            --enable-dynamic  \
            --enable-versioning=yes  \
            --disable-debug   \
            --disable-slapd \
	    --libdir=/usr/lib32 \

make 

# Install
mkdir -p $PKG_DIR/usr/lib32
make DESTDIR=$PWD/DESTDIR install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /

rm -rf $DIR
