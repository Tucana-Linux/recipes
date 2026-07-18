---
name: ayatana-ido
version: 0.10.4
src: https://github.com/AyatanaIndicators/ayatana-ido/archive/refs/tags/{version}.tar.gz
depends: [cairo, gdk-pixbuf, glib, gtk3, pango]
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
