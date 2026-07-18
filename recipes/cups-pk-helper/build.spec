---
name: cups-pk-helper
version: 0.2.7
src: https://www.freedesktop.org/software/cups-pk-helper/releases/cups-pk-helper-{version}.tar.xz
depends: [polkit, cups]
---
# Get Package

# Build

mkdir build
cd build

meson setup --prefix=/usr ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
