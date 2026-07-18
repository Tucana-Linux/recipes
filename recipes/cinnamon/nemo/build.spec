---
name: nemo
version: 6.2.6
src: https://github.com/linuxmint/nemo/archive/{version}.tar.gz
depends: [cinnamon-desktop, dconf, exempi, gvfs, libnotify, libxml2, python]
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
