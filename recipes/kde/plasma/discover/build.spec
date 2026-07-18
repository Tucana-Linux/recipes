---
name: discover
version: 6.4.0
src: https://download.kde.org/stable/plasma/{version}/discover-{version}.tar.xz
depends: [flatpak, glibc, kcmutils, kconfig, kcoreaddons, kcrash, kdbusaddons, ki18n, kiconthemes, kidletime, kio, kirigami, kirigami-addons, kjobwidgets, knewstuff, knotifications, kservice, kstatusnotifieritem, kuserfeedback, kwidgetsaddons, kwindowsystem, purpose, attica, libgcc, qcoro, qt6, appstream]
make_depends: [flatpak]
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
