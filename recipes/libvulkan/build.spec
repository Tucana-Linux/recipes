---
name: libvulkan
version: 1.4.349
src: https://github.com/KhronosGroup/Vulkan-Loader/archive/v{version}.tar.gz
depends: [glibc]
make_depends: [vulkan-headers, glibc, cmake, git]
---
# Get Package

# Build

mkdir build
cd build
cmake -DCMAKE_INSTALL_PREFIX=/usr -DCMAKE_INSTALL_SYSCONFDIR=/etc -DVULKAN_HEADERS_INSTALL_DIR=/usr ..
make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
