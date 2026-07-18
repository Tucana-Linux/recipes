---
name: libkdcraw
version: 25.04.2
src: https://download.kde.org/stable/release-service/{version}/src/libkdcraw-{version}.tar.xz
depends: [kf6, libraw]
---
# Get Package

# Build

mkdir build
cd build
cmake -DCMAKE_INSTALL_PREFIX=/usr \
      -DCMAKE_BUILD_TYPE=Release         \
      -DBUILD_TESTING=OFF                \
      -DQT_MAJOR_VERSION=6 \
      -Wno-dev ..

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
