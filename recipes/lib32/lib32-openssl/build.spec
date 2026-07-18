---
name: lib32-openssl
version: 3.6.2
src: https://www.openssl.org/source/openssl-{version}.tar.gz
depends: [lib32-glibc, lib32-libgcc, openssl]
make_depends: [binutils, coreutils, gcc, make, perl]
---
# Get Package

# Build
./config --prefix=/usr         \
         --openssldir=/etc/ssl \
         --libdir=lib32          \
         shared                \
         zlib-dynamic \
	 linux-generic32 \
	 enable-ktls \

make 

# Install
sed -i '/INSTALL_LIBS/s/libcrypto.a libssl.a//' Makefile
mkdir -p $PKG_DIR/usr/lib32
make DESTDIR=$PWD/DESTDIR install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
