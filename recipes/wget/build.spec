---
name: wget
version: 1.25.0
src: https://gnu.mirror.constant.com/wget/wget-{version}.tar.gz
depends: [ca-certificates, glibc, libidn2, pcre2, zlib, python, nettle, libpsl, gnutls]
---
# Get Package

# Build

./configure --prefix=/usr      \
            --sysconfdir=/etc  \
            --with-ssl=openssl

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
