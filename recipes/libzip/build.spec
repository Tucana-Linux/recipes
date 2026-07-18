---
name: libzip
version: 1.11.4
src: https://libzip.org/download/libzip-{version}.tar.xz
depends: [bzip2, gnutls, openssl, zlib, zstd]
make_depends: [cmake]
---
#ARCH_PKG=libzip
#ARCH_VAR=pkgver

# Get Package

# Build

mkdir build
cd build
cmake -DCMAKE_INSTALL_PREFIX=/usr -DCMAKE_BUILD_TYPE=Release ..

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
