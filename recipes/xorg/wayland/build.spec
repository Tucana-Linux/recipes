---
name: wayland
version: 1.25.0
src: https://gitlab.freedesktop.org/wayland/wayland/-/releases/{version}/downloads/wayland-{version}.tar.xz
depends: [libxml2]
---
# Get Package

# Build

mkdir build
cd build

meson --prefix=/usr       \
      --buildtype=release \
      -Ddocumentation=false

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
