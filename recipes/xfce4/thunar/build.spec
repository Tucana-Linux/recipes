---
name: thunar
version: 4.21.5
src: https://archive.xfce.org/src/xfce/thunar/4.21/thunar-{version}.tar.xz
depends: [libxfce4ui, exo, libgudev, libnotify, pcre, libexif]
make_depends: [openssh]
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
