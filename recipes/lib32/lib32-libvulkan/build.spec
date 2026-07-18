---
name: lib32-libvulkan
version: 1.4.349
src: https://github.com/KhronosGroup/Vulkan-Loader/archive/v{version}.tar.gz
depends: [lib32-glibc, libvulkan]
make_depends: [vulkan-headers, glibc, cmake, git]
---
# Get Package

# Build

export CFLAGS+="-m32" 
export CXXFLAGS+="-m32"
export PKG_CONFIG="i686-pc-linux-gnu-pkg-config"

mkdir build
cd build
cmake -DCMAKE_INSTALL_PREFIX=/usr -DCMAKE_INSTALL_SYSCONFDIR=/etc -DVULKAN_HEADERS_INSTALL_DIR=/usr -DCMAKE_INSTALL_LIBDIR=lib32 ..
make 

# Install

mkdir -p $PKG_DIR/usr/lib32
make DESTDIR=$PWD/DESTDIR install
cp -Rv DESTDIR/usr/lib32/* $PKG_DIR/usr/lib32
rm -rf DESTDIR
make DESTDIR=/pkgs/lib32-test install
cp -rpv $PKG_DIR/* /
