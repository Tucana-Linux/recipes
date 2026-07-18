---
name: upower
version: 1.91.2
src: https://gitlab.freedesktop.org/upower/upower/-/archive/v{version}/upower-v{version}.tar.bz2
depends: [libgudev, libusb, polkit, gobject-introspection]
---
# Get Package

# Build
sed '/parse_version/d' -i src/linux/integration-test.py

mkdir build &&
cd    build &&

meson --prefix=/usr       \
      --buildtype=release \
      -Dgtk-doc=false     \
      -Dman=true         \
      ..                   && 

ninja

# Install
ninja install && DESTDIR=$PKG_DIR ninja install

sudo
