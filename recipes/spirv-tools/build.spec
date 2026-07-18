---
name: spirv-tools
version: 1.4.341.0
src: https://github.com/KhronosGroup/SPIRV-Tools/archive/vulkan-sdk-{version}/SPIRV-Tools-{version}.tar.gz
depends: [libgcc]
make_depends: [spirv-headers]
---
#NLFS

#TAG_OVERRIDE

# Get Package

# Build
mkdir build
cd build
cmake -DCMAKE_INSTALL_PREFIX=/usr -DSPIRV_TOOLS_BUILD_STATIC=OFF -DCMAKE_INSTALL_LIBDIR=lib  -DSPIRV-Headers_SOURCE_DIR=/usr -DBUILD_SHARED_LIBS=ON -DCMAKE_BUILD_TYPE=None -DSPIRV_WERROR=off ..

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
