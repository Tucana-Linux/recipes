---
name: xmlto
version: 0.0.29
src: https://pagure.io/xmlto/archive/{version}/xmlto-{version}.tar.gz
depends: [docbook-xml, docbook-xsl, libxslt]
make_depends: [lynx]
---
#ARCH_PKG=xmlto
#ARCH_VAR=pkgver

# Get Package

# Build

autoreconf -fiv
LINKS="/usr/bin/links" ./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
