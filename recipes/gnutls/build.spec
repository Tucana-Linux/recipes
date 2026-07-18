---
name: gnutls
version: 3.8.11
src: https://www.gnupg.org/ftp/gcrypt/gnutls/v$(echo {version} | grep -o -E "3\.[0-9]+")/gnutls-{version}.tar.xz
depends: [nettle, libunistring, libtasn1]
---
#MAJOR=$(echo $PKG_VER | sed 's|.[^.]*$||g')

# Get Package

# Build

./configure --prefix=/usr \
            --disable-rpath \
            --with-default-trust-store-pkcs11="pkcs11:"

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
