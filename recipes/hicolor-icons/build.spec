---
name: hicolor-icons
version: 0.18
src: https://icon-theme.freedesktop.org/releases/hicolor-icon-theme-{version}.tar.xz
---
# Get Package

# Build
mkdir build
cd build
meson setup --prefix=/usr --buildtype=release ..

# Install
sudo DESTDIR=$PKG_DIR ninja install
sudo ninja install

sudo
