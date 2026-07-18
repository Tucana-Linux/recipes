---
name: qca
version: 2.3.10
src: https://download.kde.org/stable/qca/{version}/qca-{version}.tar.xz
depends: [ca-certificates, qt6, which]
make_depends: [cmake]
---
# Get Package

# Build

sed -i 's@cert.pem@certs/ca-bundle.crt@' CMakeLists.txt

mkdir build
cd build

cmake -D CMAKE_INSTALL_PREFIX=/usr \
      -D CMAKE_BUILD_TYPE=Release                \
      -D QCA_MAN_INSTALL_DIR:PATH=/usr/share/man \
      -D QCA_INSTALL_IN_QT_PREFIX=ON \
      -D QT6=ON \
      -D BUILD_TESTS=OFF \
      -G Ninja \
      ..

ninja
# Install
sudo DESTDIR=$PKG_DIR ninja install
sudo ninja install
