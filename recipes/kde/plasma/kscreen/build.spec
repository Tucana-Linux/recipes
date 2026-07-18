---
name: kscreen
version: 6.4.0
src: https://download.kde.org/stable/plasma/{version}/kscreen-{version}.tar.xz
depends: [kcmutils, kconfig, kcoreaddons, kdbusaddons, kdeclarative, ki18n, kirigami, ksvg, kwindowsystem, layer-shell-qt, libkscreen, libX11, libxcb, libXi, libplasma, plasma5support, qt6]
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
