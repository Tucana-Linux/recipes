---
name: mpc
version: 1.3.1
src: https://gnu.mirror.constant.com/mpc/mpc-{version}.tar.gz
---
# Get Package

# Build

./configure --prefix=/usr    \
            --disable-static \

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
