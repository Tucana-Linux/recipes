---
name: desktop-file-utils
version: 0.28
src: https://www.freedesktop.org/software/desktop-file-utils/releases/desktop-file-utils-{version}.tar.xz
depends: [glib]
---
# Get Package

# Build

mkdir build
cd build

rm -fv /usr/bin/desktop-file-edit
meson setup --prefix=/usr --buildtype=release ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
