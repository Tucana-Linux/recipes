---
name: btop
version: 1.4.6
src: https://github.com/aristocratos/btop/archive/refs/tags/v{version}.tar.gz
depends: [glibc, libgcc]
make_depends: [cmake]
---
# Get Package

# Build

mkdir build
cd build

cmake -DCMAKE_INSTALL_PREFIX=/usr -DCMAKE_BUILD_TYPE=Release -G Ninja ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
