---
name: playerctl
version: 2.4.1
src: https://github.com/altdesktop/playerctl/archive/refs/tags/v{version}.tar.gz
depends: [glib]
---
# Get Package

# Build

mkdir build
cd build

meson --prefix=/usr ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
