---
name: asciidoc
version: 10.2.1
src: https://github.com/asciidoc-py/asciidoc-py/releases/download/{version}/asciidoc-{version}.tar.gz
depends: [base]
---
# Get Package

# Build
sed -i 's:doc/testasciidoc.1::' Makefile.in &&
rm doc/testasciidoc.1.txt
autoreconf -i
./configure --prefix=/usr     \
            --sysconfdir=/etc \

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
