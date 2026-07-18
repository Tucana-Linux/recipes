---
name: glslang
version: 16.2.0
src: https://github.com/KhronosGroup/glslang/archive/refs/tags/{version}.tar.gz
depends: [libgcc]
make_depends: [spirv-tools, cmake, spirv-headers]
---
# Get Package

# Build
mkdir build
cd build
cmake -DCMAKE_INSTALL_PREFIX=/usr -DCMAKE_BUILD_TYPE=Release -DALLOW_EXTERNAL_SPIRV_TOOLS=ON -DBUILD_SHARED_LIBS=ON -G Ninja ..

ninja

# Install
sudo DESTDIR=$PKG_DIR ninja install
sudo ninja install
