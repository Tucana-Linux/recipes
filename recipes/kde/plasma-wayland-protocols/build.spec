---
name: plasma-wayland-protocols
version: 1.18.0
src: https://download.kde.org/stable/plasma-wayland-protocols/plasma-wayland-protocols-{version}.tar.xz
---
# Get Package

# Build

mkdir build
cd build
cmake -DCMAKE_INSTALL_PREFIX=/usr ..

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
