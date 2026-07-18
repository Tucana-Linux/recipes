---
name: yelp
version: 49.0
src: https://download.gnome.org/sources/yelp/{major}/yelp-{version}.tar.xz
depends: [webkitgtk4.1, gsettings-desktop-schemas, webkitgtk, yelp-xsl, desktop-file-utils, libhandy]
make_depends: [libhandy, gtk-doc]
---
# Get Package

# Build
mkdir build
cd build
meson setup --prefix=/usr --buildtype=release

ninja
# Install
sudo ninja install
sudo DESTDIR=$PKG_DIR ninja install
