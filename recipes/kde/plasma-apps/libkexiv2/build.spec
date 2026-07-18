---
name: libkexiv2
version: 25.04.2
src: https://download.kde.org/stable/release-service/{version}/src/libkexiv2-{version}.tar.xz
depends: [exiv2, kf6]
---
# Get Package

# Build

mkdir build
cd build

cmake -DCMAKE_INSTALL_PREFIX=/usr \
      -DCMAKE_BUILD_TYPE=Release         \
      -DBUILD_TESTING=OFF                \
      -DBUILD_WITH_QT6=ON       \
      -Wno-dev ..

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
