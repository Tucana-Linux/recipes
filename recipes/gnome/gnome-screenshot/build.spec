---
name: gnome-screenshot
version: 41.0
src: https://download.gnome.org/sources/gnome-screenshot/{major}/gnome-screenshot-{version}.tar.xz
depends: [gtk3, libcanberra, libhandy]
---
# Get Package

# Build

# Fix build with meson 0.62 and newer 
sed -i '/merge_file/{n;d}' data/meson.build

mkdir build
cd build
meson --prefix=/usr --buildtype=release ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install

sudo
