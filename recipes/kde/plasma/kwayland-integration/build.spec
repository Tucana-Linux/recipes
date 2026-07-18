---
name: kwayland-integration
version: 6.4.0
src: https://download.kde.org/stable/plasma/{version}/kwayland-integration-{version}.tar.xz
depends: [kwayland5, kwindowsystem5, qt5, wayland]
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
