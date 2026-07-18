---
name: fmt
version: 12.1.0
src: https://github.com/fmtlib/fmt/archive/refs/tags/{version}.tar.gz
depends: [libgcc]
---
# Get Package

# Build
mkdir build
cd build
cmake -DCMAKE_INSTALL_PREFIX=/usr -DINSTALL_LIBDIR=/usr/lib -DBUILD_SHARED_LIBS=on ..

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
