---
name: power-profiles-daemon
version: 0.30
src: https://gitlab.freedesktop.org/upower/power-profiles-daemon/-/archive/{version}/power-profiles-daemon-{version}.tar.gz
depends: [polkit, upower]
make_depends: [meson, dbusmock]
---
# Get Package

# Build

mkdir build
cd build
meson setup --prefix=/usr --buildtype=release -Dtests=false ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
