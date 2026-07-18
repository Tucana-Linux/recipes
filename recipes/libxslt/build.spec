---
name: libxslt
version: 1.1.45
src: https://download.gnome.org/sources/libxslt/1.1/libxslt-{version}.tar.xz
depends: [libxml2, docbook-xml, docbook-xsl]
make_depends: [libxml2, docbook-xml, docbook-xsl]
---
# Get Package

# Build
./configure --prefix=/usr --disable-static

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
