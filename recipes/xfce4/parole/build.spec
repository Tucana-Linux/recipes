---
name: parole
version: 4.20.0
src: https://archive.xfce.org/src/apps/parole/4.20/parole-{version}.tar.xz
depends: [gst-plugins-base, gst-plugins-good, libxfce4ui, libnotify]
---
# Get Package

# Build
mkdir build
cd build
meson setup --prefix=/usr --buildtype=release ..

# Install
sudo DESTDIR=$PKG_DIR ninja install
sudo ninja install
