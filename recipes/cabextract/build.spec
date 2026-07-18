---
name: cabextract
version: 1.11
src: https://cabextract.org.uk/cabextract-{version}.tar.gz
---
#ARCH_PKG=cabextract
#ARCH_VAR=pkgver

# Get Package

# Build

./configure --prefix=/usr \
              --sysconfdir=/etc \
              --mandir=/usr/share/man

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
