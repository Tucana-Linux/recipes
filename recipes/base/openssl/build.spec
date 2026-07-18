---
name: openssl
version: 3.6.2
src: https://www.openssl.org/source/openssl-{version}.tar.gz
depends: [glibc, perl]
make_depends: [binutils, coreutils, gcc, make, perl]
---
# Get Package

# Build

./config --prefix=/usr         \
         --openssldir=/etc/ssl \
         --libdir=lib          \
         shared                \
         zlib-dynamic

make 

# Install
sed -i '/INSTALL_LIBS/s/libcrypto.a libssl.a//' Makefile
sudo make DESTDIR=$PKG_DIR install
sudo make install
