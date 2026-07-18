---
name: gnome-color-manager
version: 3.36.0
src: https://download.gnome.org/sources/gnome-color-manager/3.36/gnome-color-manager-{version}.tar.xz
depends: [appstream-glib, colord, gtk3, itstool, lcms, libcanberra, libexif]
---
# Get Package

# Build

sed /subdir\(\'man/d -i meson.build
mkdir build &&
cd    build &&

meson setup --prefix=/usr --buildtype=release ..

ninja 

# Install
ninja install
DESTDIR=$PKG_DIR ninja install

sudo
