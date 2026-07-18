---
name: timezonemap
version: 0.4.5.3
src: https://github.com/dashea/timezonemap/archive/refs/tags/{version}.tar.gz
---
# Get Package

# Build

./autogen.sh
./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
