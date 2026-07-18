---
name: conky
version: 1.22.3
src: https://github.com/brndnmtthws/conky/archive/refs/tags/v{version}.tar.gz
depends: [xorg, lua, curl, glib, imlib2, pulseaudio, network-manager, libxml2]
---
# Get Package

# Build

mkdir build
cd build
cmake -DCMAKE_INSTALL_PREFIX=/usr ..

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
