---
name: plasma-vault
version: 6.4.0
src: https://download.kde.org/stable/plasma/{version}/plasma-vault-{version}.tar.xz
depends: [plasma-activities, kconfig, kcoreaddons, kdbusaddons, ki18n, kio, kirigami, kitemmodels, kservice, kwidgetsaddons, libksysguard, libplasma, plasma-workspace, qt6]
---
# Get Package

# Build

sed -i '/^#include/ a #include <QDebug>' kded/engine/commandresult.h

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
