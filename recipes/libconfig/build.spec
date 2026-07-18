---
name: libconfig
version: 1.8.2
src: https://github.com/hyperrealm/libconfig/archive/v{version}/libconfig-v{version}.tar.gz
---
# Get Package

# Build
autoreconf -fiv

./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
