---
name: libksysguard
version: 6.4.0
src: https://download.kde.org/stable/plasma/{version}/libksysguard-{version}.tar.xz
depends: [kauth, kconfig, kcoreaddons, kdeclarative, ki18n, kirigami, kitemmodels, knewstuff, kpackage, kquickcharts, kservice, libnl, libpcap, lm-sensors, solid, zlib, qt6]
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
