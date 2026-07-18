---
name: cinnamon-menus
version: 6.2.0
src: https://github.com/linuxmint/cinnamon-menus/archive/{version}.tar.gz
depends: [glib]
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
