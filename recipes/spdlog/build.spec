---
name: spdlog
version: 1.17.0
src: https://github.com/gabime/spdlog/archive/refs/tags/v{version}.tar.gz
depends: [fmt]
---
#NLFS

# Get Package

# Build
mkdir build
cd build
cmake -DCMAKE_INSTALL_PREFIX=/usr -DINSTALL_LIBDIR=/usr/lib -DBUILD_SHARED_LIBS=on ..

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
