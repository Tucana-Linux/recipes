---
name: libsoup3
version: 3.6.5
src: https://download.gnome.org/sources/libsoup/3.6/libsoup-{version}.tar.xz
depends: [sysprof, glib-networking, libpsl, libxml2, sqlite, gobject-introspection, vala, mitkrb]
---
# Get Package

# Build

mkdir build &&
cd    build &&

meson --prefix=/usr       \
      --buildtype=release \
      -Dvapi=enabled      \
      -Dgssapi=disabled   \
      -Dsysprof=enabled \
      ..                  &&

ninja 

# Install
ninja install
DESTDIR=$PKG_DIR ninja install
