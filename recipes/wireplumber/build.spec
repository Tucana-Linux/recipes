---
name: wireplumber
version: 0.5.14
src: https://gitlab.freedesktop.org/pipewire/wireplumber/-/archive/{version}/wireplumber-{version}.tar.bz2
depends: [pipewire, glib, systemd, lua]
---
# Get Package

# Build

mkdir build
cd build

meson setup --prefix=/usr --buildtype=release -Dsystem-lua=true .. 

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install

sudo
