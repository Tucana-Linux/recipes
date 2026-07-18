---
name: keyutils
version: 1.6.3
src: http://deb.debian.org/debian/pool/main/k/keyutils/keyutils_{version}.orig.tar.gz
depends: [mitkrb]
---
# Get Package

# Build
sed -i 's:$(LIBDIR)/$(PKGCONFIG_DIR):/usr/lib/pkgconfig:' Makefile 

make 

# Install
sudo make NO_ARLIB=1 LIBDIR=/usr/lib BINDIR=/usr/bin SBINDIR=/usr/sbin DESTDIR=$PKG_DIR install
sudo make install
