---
name: kactivitymanagerd
version: 6.4.0
src: https://download.kde.org/stable/plasma/{version}/kactivitymanagerd-{version}.tar.xz
depends: [glibc, kconfig, kcoreaddons, kcrash, kglobalaccel, ki18n, kio, kservice, kwindowsystem, kxmlgui]
make_depends: [boost, ecm]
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
