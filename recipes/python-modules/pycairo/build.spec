---
name: pycairo
version: 1.29.0
src: https://github.com/pygobject/pycairo/releases/download/v{version}/pycairo-{version}.tar.gz
depends: [cairo]
---
GNOME_MAJOR=43
GNOME_MINOR=0

# Get Package

# Build

mkdir build &&
cd    build &&

meson --prefix=/usr --buildtype=release ..

ninja 

# Install
ninja install
DESTDIR=$PKG_DIR ninja install
