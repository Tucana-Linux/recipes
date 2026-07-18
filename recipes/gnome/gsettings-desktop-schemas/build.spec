---
name: gsettings-desktop-schemas
version: 50.0
src: https://download.gnome.org/sources/gsettings-desktop-schemas/{major}/gsettings-desktop-schemas-{version}.tar.xz
---
# Get Package

# Build

sed -i -r 's:"(/system):"/org/gnome\1:g' schemas/*.in
mkdir build &&
cd    build &&
meson setup --prefix=/usr --buildtype=release ..

ninja 

# Install
ninja install
DESTDIR=$PKG_DIR ninja install

sudo
