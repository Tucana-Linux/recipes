---
name: libxfce4ui
version: 4.21.7
src: https://archive.xfce.org/src/xfce/libxfce4ui/4.21/libxfce4ui-{version}.tar.xz
depends: [libgtop, libxfce4windowing, gtk3, xfconf, startup-notification]
---
# Get Package

# Build
mkdir build
cd build
meson setup --prefix=/usr --buildtype=release ..

ninja

# Install
sudo DESTDIR=$PKG_DIR ninja install
sudo ninja install
