---
name: portaudio
version: 19.7.0
src: https://github.com/PortAudio/portaudio/archive/refs/tags/v{version}.tar.gz
depends: [glibc, libgcc]
---
# Get Package

# Build

./configure --prefix=/usr --enable-cxx

make -j1

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
