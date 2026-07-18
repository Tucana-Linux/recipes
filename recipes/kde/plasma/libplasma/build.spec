---
name: libplasma
version: 6.4.0
src: https://download.kde.org/stable/plasma/{version}/libplasma-{version}.tar.xz
depends: [plasma-activities, kcmutils, kcolorscheme, kconfig, kcoreaddons, kglobalaccel, ki18n, kiconthemes, kio, kirigami, knotifications, kpackage, ksvg, kwidgetsaddons, kwindowsystem, libglvnd, libX11, libxcb, qt6, wayland]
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
