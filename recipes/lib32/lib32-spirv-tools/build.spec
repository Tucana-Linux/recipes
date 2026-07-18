---
name: lib32-spirv-tools
version: 1.4.341.0
src: https://github.com/KhronosGroup/SPIRV-Tools/archive/vulkan-sdk-{version}/SPIRV-Tools-{version}.tar.gz
depends: [spirv-tools, lib32-libgcc]
make_depends: [spirv-headers]
---
#NLFS

#TAG_OVERRIDE

# Get Package

# Build

export CFLAGS+="-m32"
export CXXFLAGS+="-m32"
export PKG_CONFIG="i686-pc-linux-gnu-pkg-config"

mkdir build
cd build
cmake -DCMAKE_INSTALL_PREFIX=/usr -DCMAKE_INSTALL_LIBDIR=lib  -DSPIRV-Headers_SOURCE_DIR=/usr -DBUILD_SHARED_LIBS=ON -DCMAKE_BUILD_TYPE=None -DSPIRV_WERROR=off -DCMAKE_INSTALL_LIBDIR=lib32 ..

make 

# Install

mkdir -p $PKG_DIR/usr/lib32
make DESTDIR=$PWD/DESTDIR install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
cp -rpv $PKG_DIR/* /
