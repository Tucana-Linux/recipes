---
name: kglobalaccel5
version: 5.115
src: https://download.kde.org/stable/frameworks/{version}/kglobalaccel-{version}.0.tar.xz
depends: [qt5, kconfig5, kcoreaddons5, kwindowsystem5]
make_depends: [kcrash5, kdbusaddons5]
---
# Get Package

# Build

mkdir build
cd build

cmake -DCMAKE_INSTALL_PREFIX=/usr \
      -DCMAKE_BUILD_TYPE=Release         \
      -DBUILD_TESTING=OFF                \
      -DKF6_COMPAT_BUILD=ON              \
      -Wno-dev ..

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
