---
name: dash
version: 0.5.13.2
src: http://gondor.apana.org.au/~herbert/dash/files/dash-{version}.tar.gz
---
# Get Package

# Build

./configure --bindir=/usr/bin --mandir=/usr/share/man

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
