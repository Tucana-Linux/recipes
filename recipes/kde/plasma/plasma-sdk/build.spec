---
name: plasma-sdk
version: 6.4.0
src: https://download.kde.org/stable/plasma/{version}/plasma-sdk-{version}.tar.xz
depends: [glibc, karchive, kcmutils, kcolorscheme, kcompletion, kconfig, kconfigwidgets, kcoreaddons, kdbusaddons, kdeclarative, ki18n, kiconthemes, kio, kirigami, kitemmodels, knewstuff, kpackage, ksvg, ktexteditor, kwidgetsaddons, libplasma, plasma5support, qt6]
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
