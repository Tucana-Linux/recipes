---
name: libayatana-indicator
version: 0.9.4
src: https://github.com/AyatanaIndicators/libayatana-indicator/archive/refs/tags/{version}.tar.gz
depends: [ayatana-ido]
make_depends: [gobject-introspection, git]
---
# Get Package

# Build

mkdir build
cd build

cmake -DCMAKE_INSTALL_PREFIX=/usr -DCMAKE_BUILD_TYPE=release -G Ninja ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
