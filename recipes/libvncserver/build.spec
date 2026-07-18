---
name: libvncserver
version: 0.9.15
src: https://github.com/LibVNC/libvncserver/archive/refs/tags/LibVNCServer-{version}.tar.gz
depends: [base, gnutls, libgcrypt, libjpeg-turbo, libpng]
---
# Get Package

# Build

mkdir build
cd build

cmake -DCMAKE_INSTALL_PREFIX=/usr -Wno-dev ..

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
