---
name: plasma-disks
version: 6.4.0
src: https://download.kde.org/stable/plasma/{version}/plasma-disks-{version}.tar.xz
depends: [kauth, kcmutils, kconfig, kcoreaddons, kdbusaddons, ki18n, kinfocenter, kio, kirigami, knotifications, kservice, qt6, smartmontools, solid]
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
