---
name: at-spi2-core
version: 2.60.0
src: https://download.gnome.org/sources/at-spi2-core/2.60/at-spi2-core-{version}.tar.xz
depends: [libei, dbus, glib, libX11, libxml2, systemd]
make_depends: [libei]
---
# Get Package

# Build

mkdir build
cd build

meson setup --prefix=/usr       \
      --buildtype=release \
       ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
