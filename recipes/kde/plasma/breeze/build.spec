---
name: breeze
version: 6.4.0
src: https://download.kde.org/stable/plasma/{version}/breeze-{version}.tar.xz
depends: [kcmutils, kcolorscheme, kconfig, kcoreaddons, kdecoration, kguiaddons, ki18n, kiconthemes, kirigami, kwidgetsaddons, kwindowsystem, breeze-icons, frameworkintegration]
make_depends: [frameworkintegration5, kconfigwidgets5, kiconthemes5, kirigami2, kwindowsystem5]
---
# Get Package

# Build

# fix for qt 6.9.0
sed -i '/^#include/ a #include <QDebug>' cursors/src/kcursorgen/main.cpp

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
