---
name: x11vnc
version: 0.9.17
src: https://github.com/LibVNC/x11vnc/archive/refs/tags/{version}.tar.gz
depends: [libxcrypt, libvncserver, xorg-libs, avahi]
---
# Get Package

# Build

./autogen.sh
./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
