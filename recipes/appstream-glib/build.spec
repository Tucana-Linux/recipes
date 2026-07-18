---
name: appstream-glib
version: 0.8.3
src: http://people.freedesktop.org/~hughsient/appstream-glib/releases/appstream-glib-{version}.tar.xz
depends: [curl, gdk-pixbuf, gtk3, libarchive]
---
# Get Package

# Build

mkdir build
cd build

meson setup ..            \
      --prefix=/usr       \
      --buildtype=release \
      -Drpm=false  

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
