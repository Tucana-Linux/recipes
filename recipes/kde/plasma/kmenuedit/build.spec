---
name: kmenuedit
version: 6.4.0
src: https://download.kde.org/stable/plasma/{version}/kmenuedit-{version}.tar.xz
depends: [kcompletion, kconfig, kconfigwidgets, kcoreaddons, kdbusaddons, kglobalaccel, ki18n, kiconthemes, kio, kitemviews, kservice, kwidgetsaddons, kwindowsystem, kxmlgui, qt6, sonnet]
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
