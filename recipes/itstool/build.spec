---
name: itstool
version: 2.0.7
src: https://github.com/itstool/itstool/archive/{version}/itstool-{version}.tar.gz
depends: [python-lxml, docbook-xml]
patches:
  - itstool-2.0.7-lxml-1.patch
---
# Get Package

# Build
PYTHON=/usr/bin/python3 ./autogen.sh --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
