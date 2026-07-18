---
name: plasma5support
version: 6.4.0
src: https://download.kde.org/stable/plasma/{version}/plasma5support-{version}.tar.xz
depends: [kconfig, kcoreaddons, kguiaddons, ki18n, knotifications, libksysguard, qt6, solid]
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
