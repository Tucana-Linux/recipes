---
name: kglobalacceld
version: 6.4.0
src: https://download.kde.org/stable/plasma/{version}/kglobalacceld-{version}.tar.xz
depends: [kconfig, kcoreaddons, kcrash, kdbusaddons, kglobalaccel, kio, kjobwidgets, kservice, kwindowsystem, libX11, libxcb, qt6, xcb-util-keysyms]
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
