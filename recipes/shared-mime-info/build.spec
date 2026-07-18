---
name: shared-mime-info
version: 2.4
src: https://gitlab.freedesktop.org/xdg/shared-mime-info/-/archive/{version}/shared-mime-info-{version}.tar.gz
depends: [glib]
make_depends: [libxml2, glib]
---
# Get Package

# Build

mkdir build
cd build

meson --prefix=/usr --buildtype=release -Dupdate-mimedb=true ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
