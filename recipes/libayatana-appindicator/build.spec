---
name: libayatana-appindicator
version: 0.5.94
src: https://github.com/AyatanaIndicators/libayatana-appindicator/archive/refs/tags/{version}.tar.gz
depends: [libayatana-indicator, libdbusmenu]
make_depends: [gobject-introspection, git, gtk-doc]
---
# Get Package

# Build

mkdir build
cd build

cmake -DCMAKE_INSTALL_PREFIX=/usr -DENABLE_BINDINGS_MONO=OFF -DENABLE_GTKDOC=ON -DCMAKE_BUILD_TYPE=release -G Ninja ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
