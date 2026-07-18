---
name: kwallet
version: 6.14
src: https://download.kde.org/stable/frameworks/{version}/kwallet-{version}.0.tar.xz
depends: [libgcc, glibc, gpgme, kcolorscheme, kconfig, kcoreaddons, kdbusaddons, ki18n, knotifications, kwidgetsaddons, kwindowsystem, libgcrypt, qca, qt6]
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
