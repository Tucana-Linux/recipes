---
name: powerdevil
version: 6.4.0
src: https://download.kde.org/stable/plasma/{version}/powerdevil-{version}.tar.xz
depends: [ddcutil, plasma-activities, kauth, kcmutils, kconfig, kcoreaddons, kcrash, kdbusaddons, kglobalaccel, ki18n, kidletime, kirigami, kitemmodels, knotifications, ksvg, kwindowsystem, kxmlgui, layer-shell-qt, libkscreen, libplasma, libxcb, plasma-workspace, qt6, solid]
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
