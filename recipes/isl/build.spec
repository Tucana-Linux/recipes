---
name: isl
version: 0.27
src: https://libisl.sourceforge.io/isl-{version}.tar.xz
depends: [gmp]
---
# Get Package

# Build

./configure --prefix=/usr 

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
