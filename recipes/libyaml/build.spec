---
name: libyaml
version: 0.2.5
src: https://github.com/yaml/libyaml/releases/download/{version}/yaml-{version}.tar.gz
---
# Get Package

# Build

./configure --prefix=/usr --disable-static

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
