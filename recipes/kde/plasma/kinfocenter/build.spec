---
name: kinfocenter
version: 6.4.0
src: https://download.kde.org/stable/plasma/{version}/kinfocenter-{version}.tar.xz
depends: [dmidecode, glu, kauth, kcmutils, kconfig, kcoreaddons, kdeclarative, ki18n, kio, kirigami, kservice, pulseaudio, libusb, mesa-utils, qt6, solid, systemsettings, libvulkan, wayland-protocols]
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
