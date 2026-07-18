---
name: libgxps
version: 0.3.2
src: https://download.gnome.org/sources/libgxps/0.3/libgxps-{version}.tar.xz
depends: [gtk3, lcms, libarchive, libjpeg-turbo, libtiff]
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
