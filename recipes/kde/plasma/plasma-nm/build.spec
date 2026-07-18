---
name: plasma-nm
version: 6.4.0
src: https://download.kde.org/stable/plasma/{version}/plasma-nm-{version}.tar.xz
depends: [kcmutils, kcolorscheme, kcompletion, kconfig, kcoreaddons, kdbusaddons, kdeclarative, ki18n, kio, kirigami, knotifications, kquickcharts, ksvg, kwallet, kwidgetsaddons, kwindowsystem, network-manager, libplasma, modemmanager-qt, networkmanager-qt, plasma-workspace, prison, qca, qcoro, qt6, solid]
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
