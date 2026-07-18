---
name: libdbusmenu-qt
version: 0.9.3+16.04.20160218
src: https://launchpad.net/ubuntu/+archive/primary/+files/libdbusmenu-qt_{version}.orig.tar.gz
depends: [qt5]
---
# Get Package

# Build

mkdir build
cd build
cmake -DCMAKE_INSTALL_PREFIX=/usr \
      -DCMAKE_BUILD_TYPE=Release  \
      -DWITH_DOC=OFF              \
      -DCMAKE_POLICY_VERSION_MINIMUM=3.5 \
      -Wno-dev ..

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
