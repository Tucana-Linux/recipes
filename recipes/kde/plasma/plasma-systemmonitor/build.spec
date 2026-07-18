---
name: plasma-systemmonitor
version: 6.4.0
src: https://download.kde.org/stable/plasma/{version}/plasma-systemmonitor-{version}.tar.xz
depends: [glibc, kconfig, kcoreaddons, kdbusaddons, kdeclarative, kglobalaccel, ki18n, kiconthemes, kio, kirigami, kirigami-addons, kitemmodels, knewstuff, kquickcharts, kservice, ksystemstats, kwindowsystem, libksysguard, qt6]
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
