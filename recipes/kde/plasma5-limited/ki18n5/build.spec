---
name: ki18n5
version: 5.115
src: https://download.kde.org/stable/frameworks/{version}/ki18n-{version}.1.tar.xz
depends: [iso-codes, qt5]
---
# Get Package

# Build

mkdir build
cd build

cmake -DCMAKE_INSTALL_PREFIX=/usr \
      -DCMAKE_BUILD_TYPE=Release         \
      -DBUILD_TESTING=OFF                \
      -Wno-dev ..

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
