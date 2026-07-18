---
name: wl-clipboard
version: 2.2.1
src: https://github.com/bugaevc/wl-clipboard/archive/refs/tags/v{version}.tar.gz
depends: [wayland]
make_depends: [bash-completion, wayland-protocols, meson, ninja, xorg]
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
