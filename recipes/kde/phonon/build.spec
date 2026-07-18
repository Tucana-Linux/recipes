---
name: phonon
version: 4.12.0
src: https://download.kde.org/stable/phonon/{version}/phonon-{version}.tar.xz
depends: [phonon-backend-vlc, glib, qt6]
---
# Get Package

# Build

mkdir build
cd build

cmake -DCMAKE_INSTALL_PREFIX=/usr \
      -DCMAKE_BUILD_TYPE=Release  \
      -DPHONON_BUILD_QT5=OFF \
      .. 

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
