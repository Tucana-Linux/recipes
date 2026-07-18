---
name: cinnamon-session
version: 6.2.0
src: https://github.com/linuxmint/cinnamon-session/archive/{version}.tar.gz
depends: [xapp, libdbusmenu, cinnamon-desktop, libcanberra, libSM, libXtst]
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
