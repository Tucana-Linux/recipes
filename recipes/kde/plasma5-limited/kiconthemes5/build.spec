---
name: kiconthemes5
version: 5.115
src: https://download.kde.org/stable/frameworks/{version}/kiconthemes-{version}.0.tar.xz
depends: [qt5, karchive5]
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
