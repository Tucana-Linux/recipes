---
name: kscreenlocker
version: 6.4.0
src: https://download.kde.org/stable/plasma/{version}/kscreenlocker-{version}.tar.xz
depends: [kconfig, kcoreaddons, kcrash, kdeclarative, kglobalaccel, ki18n, kidletime, kio, kirigami, knotifications, kpackage, ksvg, kwindowsystem, kxmlgui, layer-shell-qt, libkscreen, libX11, libxcb, libXi, pam, libplasma, qt6, xcb-util-keysyms]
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
mkdir -p $PKG_DIR/etc/pam.d
cp ../kde $PKG_DIR/etc/pam.d/kde

cp ../kde-np $PKG_DIR/etc/pam.d/kde-np

cp ../kscreensaver $PKG_DIR/etc/pam.d/kscreensaver
