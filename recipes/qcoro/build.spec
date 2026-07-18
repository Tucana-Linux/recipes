---
name: qcoro
version: 0.13.0
src: https://github.com/danvratil/qcoro/archive/refs/tags/v{version}.tar.gz
depends: [qt6]
---
# Get Package

# Build

mkdir build
cd build

cmake -DCMAKE_INSTALL_PREFIX=/usr \
      -DUSE_QT_VERSION=6 \
      -DCMAKE_BUILD_TYPE=Release         \
      -DBUILD_SHARED_LIBS=ON             \
      -DBUILD_TESTING=OFF                \
      -Wno-dev ..

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
