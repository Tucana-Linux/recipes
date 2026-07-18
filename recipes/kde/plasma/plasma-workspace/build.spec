---
name: plasma-workspace
version: 6.4.0
src: https://download.kde.org/stable/plasma/{version}/plasma-workspace-{version}.tar.xz
depends: [accounts-service, appstream, fontconfig, freetype2, glibc, icu, plasma-activities, plasma-activities-stats, kactivitymanagerd, karchive, kauth, kbookmarks, kcmutils, kcolorscheme, kcompletion, kconfig, kconfigwidgets, kcoreaddons, kcrash, kde-cli-tools, kdeclarative, kded, kdbusaddons, kglobalaccel, kguiaddons, kholidays, ki18n, kiconthemes, kidletime, kio, kio-extras, kirigami, kirigami-addons, kitemmodels, kjobwidgets, knewstuff, knotifications, knotifyconfig, kpackage, kparts, kpipewire, krunner, kquickcharts, kscreenlocker, kservice, kstatusnotifieritem, ksvg, ksystemstats, ktexteditor, ktextwidgets, kuserfeedback, kwallet, kwayland, kwidgetsaddons, kwin, kwindowsystem, kxmlgui, layer-shell-qt, libcanberra, libICE, libkexiv2, libksysguard, libplasma, libqalculate, libSM, libX11, libxau, libxcb, libXcursor, libXfixes, libXft, libXtst, milou, phonon, plasma5support, prison, qcoro, qt6, solid, wayland, xcb-util, xcb-util-image, xwayland, zlib, baloo, plasma-workspace-wallpapers, plasma-integration, xdg-desktop-portal-gtk]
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
