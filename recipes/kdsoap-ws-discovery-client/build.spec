---
name: kdsoap-ws-discovery-client
version: 0.4.0
src: https://download.kde.org/stable/kdsoap-ws-discovery-client/kdsoap-ws-discovery-client-{version}.tar.xz
depends: [kdsoap]
---
#ARCH_PKG=kdsoap-ws-discovery-client
#ARCH_VAR=pkgver

# Get Package

# Build

mkdir build
cd build
cmake -DCMAKE_INSTALL_PREFIX=/usr \
      -DBUILD_QCH=OFF \
      -DQT_MAJOR_VERSION=6 \
      ..

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
