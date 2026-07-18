---
name: libgusb
version: 0.4.9
src: https://github.com/hughsie/libgusb/releases/download/{version}/libgusb-{version}.tar.xz
depends: [json-glib, libusb, glib, hwdata, vala]
---
# Get Package

# Build

mkdir build
cd build

meson setup            \
      --prefix=/usr       \
      --buildtype=release \
      -Ddocs=false ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
