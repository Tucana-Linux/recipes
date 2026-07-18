---
name: oxygen
version: 6.4.0
src: https://download.kde.org/stable/plasma/{version}/oxygen-{version}.tar.xz
depends: [frameworkintegration, glibc, kcmutils, kcolorscheme, kcompletion, kconfig, kconfigwidgets, kcoreaddons, kdecoration, kguiaddons, ki18n, kwidgetsaddons, kwindowsystem, libxcb, qt6]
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
