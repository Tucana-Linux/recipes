---
name: qca-qt5
version: 2.3.10
src: https://download.kde.org/stable/qca/{version}/qca-{version}.tar.xz
depends: [ca-certificates, qt5, which]
make_depends: [cmake]
---
# Get Package

# Build

sed -i 's@cert.pem@certs/ca-bundle.crt@' CMakeLists.txt

mkdir build
cd build

cmake -DCMAKE_INSTALL_PREFIX=/usr \
      -DCMAKE_BUILD_TYPE=Release                \
      -DQCA_MAN_INSTALL_DIR:PATH=/usr/share/man \
      -DQT6=OFF \
      ..

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
