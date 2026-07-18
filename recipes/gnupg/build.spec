---
name: gnupg
version: 2.5.17
src: https://www.gnupg.org/ftp/gcrypt/gnupg/gnupg-{version}.tar.bz2
depends: [libassuan, libgcrypt, libksba, npth, gnutls]
make_depends: [libgpg-error]
---
# Get Package

# Build

mkdir build &&
cd    build &&

../configure --prefix=/usr           \
             --localstatedir=/var    \
             --sysconfdir=/etc       \

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
