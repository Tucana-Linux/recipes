---
name: vulkan-headers
version: 1.4.349
src: https://github.com/KhronosGroup/Vulkan-Headers/archive/refs/tags/v{version}/Vulkan-Headers-{version}.tar.gz
make_depends: [cmake]
---
# Get Package

# Build

mkdir build
cd build
cmake -DCMAKE_INSTALL_PREFIX=/usr -G Ninja ..

ninja

# Install
sudo DESTDIR=$PKG_DIR ninja install
sudo ninja install
