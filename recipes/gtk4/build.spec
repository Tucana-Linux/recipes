---
name: gtk4
version: 4.22.2
src: https://download.gnome.org/sources/gtk/4.22/gtk-{version}.tar.xz
depends: [tinysparql, libvulkan, fribidi, gdk-pixbuf, graphene, iso-codes, libepoxy, libxkbcommon, pango, pygobject3, wayland-protocols, adwaita, gst-plugins-bad, gst-plugins-good, libvpx, hicolor-icons, librsvg, ffmpeg, sassc]
make_depends: [shaderc]
---
GNOME_MAJOR=43
GNOME_MINOR=0

# Get Package

# Build

mkdir build &&
cd    build &&

meson setup --prefix=/usr --buildtype=release -Dbroadway-backend=true -Dintrospection=enabled -Dvulkan=enabled ..

ninja 

# Install
ninja install
DESTDIR=$PKG_DIR ninja install

sudo
