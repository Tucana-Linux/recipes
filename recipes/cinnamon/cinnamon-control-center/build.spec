---
name: cinnamon-control-center
version: 6.2.0
src: https://github.com/linuxmint/cinnamon-control-center/archive/{version}.tar.gz
depends: [cinnamon-menus, cinnamon-settings-daemon, colord, libgnomekbd, glibmm, network-manager]
---
# Get Package

# Build

mkdir cbuild
cd cbuild

meson setup --prefix=/usr --buildtype=release

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install

rm -r *
