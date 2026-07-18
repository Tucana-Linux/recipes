---
name: packagekit-qt
version: 1.1.4
src: https://www.freedesktop.org/software/PackageKit/releases/PackageKit-Qt-{version}.tar.xz
depends: [qt6, packagekit]
---
# Get Package

# Build
mkdir build
cd build
cmake -DCMAKE_INSTALL_PREFIX=/usr -DCMAKE_BUILD_TYPE=release -DBUILD_WITH_QT6=ON ..

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
