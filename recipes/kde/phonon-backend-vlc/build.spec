---
name: phonon-backend-vlc
version: 0.12.0
src: https://download.kde.org/stable/phonon/phonon-backend-vlc/{version}/phonon-backend-vlc-{version}.tar.xz
depends: [vlc]
make_depends: [phonon]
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
