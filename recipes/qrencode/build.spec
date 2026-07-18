---
name: qrencode
version: 4.1.1
src: https://fukuchi.org/works/qrencode/qrencode-{version}.tar.bz2
depends: [libpng]
---
# Get Package

# Build

./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
