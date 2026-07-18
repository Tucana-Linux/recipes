---
name: gnome-system-monitor
version: 50.0
src: https://download.gnome.org/sources/gnome-system-monitor/{major}/gnome-system-monitor-{version}.tar.xz
depends: [libadwaita, gtkmm4, gtk4, libsigc++, itstool, libgtop, librsvg, desktop-file-utils]
make_depends: [catch2]
---
CAT=gnome

# Get Package

# Build
mkdir build
cd build

meson setup --prefix=/usr --buildtype=release ..
ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
