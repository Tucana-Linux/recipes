---
name: pulseaudio-qt
version: 1.7.0
src: https://download.kde.org/stable/pulseaudio-qt/pulseaudio-qt-{version}.tar.xz
depends: [qt6, pulseaudio]
---
# Get Package

# Build

mkdir build
cd build

cmake -DCMAKE_INSTALL_PREFIX=/usr \
      -DCMAKE_BUILD_TYPE=Release         \
      -DBUILD_TESTING=OFF                \
      -DQT_MAJOR_VERSION=6 \
      -Wno-dev ..

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
