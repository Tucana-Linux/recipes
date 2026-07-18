---
name: openal
version: 1.25.1
src: https://github.com/kcat/openal-soft/archive/refs/tags/{version}.tar.gz
depends: [libgcc]
---
#NLFS
#TAG_OVERRIDE
#ARCH_PKG=openal
#ARCH_VAR=pkgver

# Get Package

# Build

mkdir bld
cd bld

cmake -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX=/usr -Wno-dev -G Ninja ..

ninja

# Install
sudo DESTDIR=$PKG_DIR ninja install
sudo ninja install
