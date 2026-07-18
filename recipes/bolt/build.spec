---
name: bolt
version: 0.9.11
src: https://gitlab.freedesktop.org/bolt/bolt/-/archive/{version}/bolt-{version}.tar.gz
depends: [polkit]
make_depends: [asciidoc, patch, setuptools]
---
# Get Package

# Build

mkdir build
cd build

meson setup --prefix=/usr --buildtype=release

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
