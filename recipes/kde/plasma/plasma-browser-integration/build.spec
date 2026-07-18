---
name: plasma-browser-integration
version: 6.4.0
src: https://download.kde.org/stable/plasma/{version}/plasma-browser-integration-{version}.tar.xz
depends: [glibc, plasma-activities, kconfig, kcoreaddons, kcrash, kdbusaddons, kfilemetadata, ki18n, kio, kjobwidgets, kservice, kstatusnotifieritem, plasma-workspace, purpose]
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
