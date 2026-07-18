---
name: rdfind
version: 1.8.0
src: https://rdfind.pauldreik.se/rdfind-{version}.tar.gz
---
# Get Package

# Build

./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
