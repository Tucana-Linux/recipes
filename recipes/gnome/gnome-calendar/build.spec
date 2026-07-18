---
name: gnome-calendar
version: 49.0
src: https://download.gnome.org/sources/gnome-calendar/{major}/gnome-calendar-{version}.tar.xz
depends: [dconf, evolution-data-server, geoclue-glib, libgweather, evolution-data-server, libadwaita, hicolor-icons, gtk4, libical, libsoup3, pango, libgweather]
---
# Get Package

# Build

mkdir build &&
cd    build &&
meson setup --prefix=/usr --buildtype=release .. 

ninja 

# Install
ninja install
DESTDIR=$PKG_DIR ninja install

sudo 

rm -rf $DIR
