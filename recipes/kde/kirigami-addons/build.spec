---
name: kirigami-addons
version: 1.8.1
src: https://download.kde.org/stable/kirigami-addons/kirigami-addons-{version}.tar.xz
depends: [qt5]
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
