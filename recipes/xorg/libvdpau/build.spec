---
name: libvdpau
version: 1.5
src: https://gitlab.freedesktop.org/vdpau/libvdpau/-/archive/{version}/libvdpau-{version}.tar.bz2
depends: [mesa, xorg-libs]
---
# Get Package

# Build

mkdir build
cd build

meson --prefix=/usr ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
