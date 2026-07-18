---
name: qqc2-breeze-style
version: 6.4.0
src: https://download.kde.org/stable/plasma/{version}/qqc2-breeze-style-{version}.tar.xz
depends: [kcolorscheme, kconfig, kguiaddons, kiconthemes, kirigami, kquickcharts, qt6]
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
