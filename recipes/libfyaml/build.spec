---
name: libfyaml
version: 0.9.6
src: https://github.com/pantoniou/libfyaml/releases/download/v{version}/libfyaml-{version}.tar.gz
depends: [libyaml]
make_depends: [libyaml]
---
# Get Package

# Build

./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
