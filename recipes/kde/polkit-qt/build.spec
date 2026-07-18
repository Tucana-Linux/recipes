---
name: polkit-qt
version: 0.200.0
src: https://download.kde.org/stable/polkit-qt-1/polkit-qt-1-{version}.tar.xz
depends: [polkit, qt6]
---
# Get Package

# Build

mkdir build
cd build

cmake -DCMAKE_INSTALL_PREFIX=/usr \
      -DCMAKE_BUILD_TYPE=Release  \
      -DQT_MAJOR_VERSION=6        \
      -Wno-dev ..

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
