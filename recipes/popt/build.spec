---
name: popt
version: 1.19
src: http://ftp.rpm.org/popt/releases/popt-1.x/popt-{version}.tar.gz
---
# Get Package

# Build

./configure --prefix=/usr --disable-static

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
