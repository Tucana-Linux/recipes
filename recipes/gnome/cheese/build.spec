---
name: cheese
version: 44.1
src: https://download.gnome.org/sources/cheese/{major}/cheese-{version}.tar.xz
depends: [clutter-gst, clutter-gtk, gnome-desktop, gst-plugins-bad, gst-plugins-good, v4l-utils, libcanberra, libgudev, gnome-video-effects, gobject-introspection, vala, cogl, appstream-glib]
---
# Is in alpha?

# Get Package

# Build

mkdir build &&
cd    build &&

meson --prefix=/usr --buildtype=release -Dgtk_doc=true ..

ninja 

# Install
ninja install
DESTDIR=$PKG_DIR ninja install

sudo
