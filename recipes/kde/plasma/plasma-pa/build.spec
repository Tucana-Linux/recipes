---
name: plasma-pa
version: 6.4.0
src: https://download.kde.org/stable/plasma/{version}/plasma-pa-{version}.tar.xz
depends: [glib, glibc, kcmutils, kconfig, kcoreaddons, kdbusaddons, kdeclarative, kglobalaccel, ki18n, kirigami, kitemmodels, kstatusnotifieritem, ksvg, libcanberra, libplasma, plasma-workspace, pulseaudio-qt, qt6]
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
