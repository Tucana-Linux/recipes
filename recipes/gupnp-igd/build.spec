---
name: gupnp-igd
version: 1.6.0
src: https://download.gnome.org/sources/gupnp-igd/1.6/gupnp-igd-{version}.tar.xz
depends: [glibc, gupnp]
---
#TAG_OVERRIDE

# Get Package

# Build

mkdir build
cd build

meson setup --prefix=/usr --buildtype=release ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
