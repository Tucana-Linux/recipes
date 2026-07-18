---
name: libnvme
version: 1.16.1
src: https://github.com/linux-nvme/libnvme/archive/v{version}/libnvme-{version}.tar.gz
depends: [json-c, swig, keyutils]
---
# Get Package

# Build

mkdir build
cd build

meson setup --prefix=/usr --buildtype=release -D libdbus=auto ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
