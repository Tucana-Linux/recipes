---
name: ddccontrol-db
version: 20260120
src: https://github.com/ddccontrol/ddccontrol-db/archive/refs/tags/{version}.tar.gz
make_depends: [intltool, check, perl-xml-parser]
---
# Get Package

# Build
./autogen.sh
./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
