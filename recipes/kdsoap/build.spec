---
name: kdsoap
version: 2.3.0
src: https://github.com/KDAB/KDSoap/releases/download/kdsoap-{version}/kdsoap-{version}.tar.gz
depends: [qt6]
---
# Get Package

# Build
mkdir build
cd build
cmake -DCMAKE_INSTALL_PREFIX=/usr \
      -DCMAKE_BUILD_TYPE=Release  \
      -DKDSoap_QT6=ON \
      ..

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
