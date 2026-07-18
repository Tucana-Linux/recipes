---
name: mtools
version: 4.0.49
src: http://gnu.mirror.constant.com/mtools/mtools-{version}.tar.gz
depends: [xorg-libs]
---
# Get Package

# Build

./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
