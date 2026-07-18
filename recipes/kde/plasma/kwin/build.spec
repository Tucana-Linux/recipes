---
name: kwin
version: 6.4.0
src: https://download.kde.org/stable/plasma/{version}/kwin-{version}.tar.xz
depends: [breeze, plasma-activities, kauth, kcmutils, kcolorscheme, kconfig, kconfigwidgets, kcoreaddons, kcrash, kdbusaddons, kdeclarative, kdecoration, kglobalaccel, kglobalacceld, kguiaddons, ki18n, kidletime, kirigami, kitemmodels, knewstuff, knotifications, kpackage, kquickcharts, kscreenlocker, kservice, ksvg, kwayland, kwidgetsaddons, kwindowsystem, kxmlgui, lcms, libdisplay-info, libdrm, libei, libepoxy, libinput, libX11, libxcb, libxcvt, libXi, libxkbcommon, mesa, pipewire, libplasma, qt6, wayland, xcb-util-cursor, xcb-util-keysyms, xcb-util-wm]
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
