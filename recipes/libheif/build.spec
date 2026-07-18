---
name: libheif
version: 1.20.2
src: https://github.com/strukturag/libheif/releases/download/v{version}/libheif-{version}.tar.gz
depends: [ffmpeg, libde265]
make_depends: [go]
---
# Get Package
go env -w GO111MODULE=off

# Build

mkdir build
cd build
cmake -DCMAKE_INSTALL_PREFIX=/usr ..

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
