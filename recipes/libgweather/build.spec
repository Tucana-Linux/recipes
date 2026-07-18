---
name: libgweather
version: 4.4.4
src: https://download.gnome.org/sources/libgweather/4.4/libgweather-{version}.tar.xz
depends: [geocode-glib, gtk3, libsoup3, gobject-introspection, vala, geocode-glib-2]
patches:
  - https://www.linuxfromscratch.org/patches/blfs/svn/libgweather-4.4.4-upstream_fix-1.patch
---
# Get Package

# Build
mkdir build &&
cd    build &&

meson setup --prefix=/usr --buildtype=release -Dgtk_doc=true ..

ninja 

# Install
ninja install
DESTDIR=$PKG_DIR ninja install

sudo
