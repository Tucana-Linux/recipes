---
name: kdeplasma-addons
version: 6.4.0
src: https://download.kde.org/stable/plasma/{version}/kdeplasma-addons-{version}.tar.xz
depends: [icu, kauth, kcmutils, kconfig, kcoreaddons, kdbusaddons, kdeclarative, kglobalaccel, kholidays, ki18n, kiconthemes, kio, kirigami, kirigami-addons, kitemmodels, kjobwidgets, knewstuff, knotifications, kpackage, krunner, kservice, ksvg, kunitconversion, kwidgetsaddons, kwin, kwindowsystem, kxmlgui, libplasma, plasma-workspace, plasma5support, sonnet]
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
