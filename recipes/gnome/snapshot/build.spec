---
name: snapshot
version: 50.0
src: https://download.gnome.org/sources/snapshot/{major}/snapshot-{version}.tar.xz
depends: [pipewire, gtk4, libadwaita, pipewire, gst-plugins-bad]
make_depends: [rustc]
---
# Get Package

# Build

mkdir build &&
cd    build &&

meson setup --prefix=/usr --buildtype=release

ninja 

# Install
ninja install
DESTDIR=$PKG_DIR ninja install

sudo
