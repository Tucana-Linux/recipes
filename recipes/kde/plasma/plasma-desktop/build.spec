---
name: plasma-desktop
version: 6.4.0
src: https://download.kde.org/stable/plasma/{version}/plasma-desktop-{version}.tar.xz
depends: [libwacom, attica, baloo, icu, kauth, kbookmarks, kcmutils, kcodecs, kcompletion, kconfig, kconfigwidgets, kcoreaddons, kcrash, kdbusaddons, kdeclarative, kglobalaccel, kguiaddons, ki18n, kiconthemes, kio, kirigami, kirigami-addons, kitemmodels, kitemviews, kjobwidgets, kmenuedit, knewstuff, knotifications, knotifyconfig, kpackage, kpipewire, krunner, kservice, ksvg, kwidgetsaddons, kwindowsystem, kxmlgui, libcanberra, libksysguard, libX11, libxcb, libXcursor, libXi, libxkbcommon, libxkbfile, libplasma, plasma-activities, plasma-activities-stats, plasma-workspace, plasma5support, polkit-kde-agent-1, powerdevil, qt6, sdl2, solid, sonnet, systemsettings, wayland, xcb-util-keysyms, xdg-user-dirs, bluedevil, glib, ibus, kscreen, libaccounts-qt, packagekit-qt, plasma-nm, plasma-pa]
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
