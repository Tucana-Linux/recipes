---
name: umockdev
version: 0.19.7
src: https://github.com/martinpitt/umockdev/releases/download/{version}/umockdev-{version}.tar.xz
depends: [libgudev, libpcap, vala]
---
# Get Package

# Build

mkdir build
cd build

meson setup --prefix=/usr --buildtype=release ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
