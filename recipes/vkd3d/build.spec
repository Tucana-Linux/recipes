---
name: vkd3d
version: 1.19
src: https://dl.winehq.org/vkd3d/source/vkd3d-{version}.tar.xz
depends: [spirv-tools, libgcc]
make_depends: [perl-json, spirv-headers]
---
# Get Package

# Build

./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
