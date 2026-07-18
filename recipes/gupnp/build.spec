---
name: gupnp
version: 1.6.9
src: https://download.gnome.org/sources/gupnp/1.6/gupnp-{version}.tar.xz
depends: [gssdp, libsoup3, glib, libxml2]
make_depends: [gi-docgen, gobject-introspection, vala]
---
#TAG_OVERRIDE

# Get Package

# Build

mkdir build
cd build

meson setup --prefix=/usr --buildtype=release ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
