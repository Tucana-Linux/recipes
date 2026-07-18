---
name: milou
version: 6.4.0
src: https://download.kde.org/stable/plasma/{version}/milou-{version}.tar.xz
depends: [kconfig, kirigami, krunner, ksvg, libplasma, qt6]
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
