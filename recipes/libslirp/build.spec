---
name: libslirp
version: 4.9.1
src: https://gitlab.freedesktop.org/slirp/libslirp/-/archive/v{version}/libslirp-v{version}.tar.bz2
depends: [glib]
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
