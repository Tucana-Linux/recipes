---
name: rtkit
version: 0.13
src: https://github.com/heftig/rtkit/releases/download/v{version}/rtkit-{version}.tar.xz
depends: [dbus, polkit, systemd]
---
# Get Package

# Build

mkdir build
cd build

meson setup --prefix=/usr --buildtype=release ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install

sudo
