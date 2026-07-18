---
name: kde-cli-tools
version: 6.4.0
src: https://download.kde.org/stable/plasma/{version}/kde-cli-tools-{version}.tar.xz
depends: [kcmutils, kcompletion, kconfig, kcoreaddons, kdesu, ki18n, kiconthemes, kio, kparts, kservice, kwidgetsaddons, kwindowsystem]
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
