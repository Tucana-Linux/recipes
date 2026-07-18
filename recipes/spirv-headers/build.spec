---
name: spirv-headers
version: 1.4.341.0
src: https://github.com/KhronosGroup/SPIRV-Headers/archive/refs/tags/vulkan-sdk-{version}/spirv-headers-{version}.tar.gz
---
#NLFS

# Get Package

# Build

mkdir build
cd build
cmake -DCMAKE_INSTALL_PREFIX=/usr ..

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
