---
name: systemsettings
version: 6.4.0
src: https://download.kde.org/stable/plasma/{version}/systemsettings-{version}.tar.xz
depends: [glibc, plasma-activities, kauth, kcmutils, kcolorscheme, kconfig, kconfigwidgets, kcoreaddons, kcrash, kdbusaddons, ki18n, kio, kirigami, kitemmodels, kitemviews, kjobwidgets, krunner, kservice, kwidgetsaddons, kwindowsystem, kxmlgui, qt6]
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
