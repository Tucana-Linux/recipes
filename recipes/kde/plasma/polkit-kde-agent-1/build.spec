---
name: polkit-kde-agent-1
version: 6.4.0
src: https://download.kde.org/stable/plasma/{version}/polkit-kde-agent-1-{version}.tar.xz
depends: [kcoreaddons, kcrash, kdbusaddons, ki18n, kirigami, kwindowsystem, polkit-qt, qt6]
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
