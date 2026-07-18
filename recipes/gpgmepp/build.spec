---
name: gpgmepp
version: 2.0.0
src: https://www.gnupg.org/ftp/gcrypt/gpgmepp/gpgmepp-{version}.tar.xz
depends: [gpgme, libgpg-error]
---
# Get Package

# Build

mkdir build
cd build
cmake -DCMAKE_INSTALL_PREFIX=/usr -DCMAKE_BUILD_TYPE=Release ..

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
