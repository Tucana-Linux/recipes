---
name: libnotify
version: 0.8.8
src: https://download.gnome.org/sources/libnotify/0.8/libnotify-{version}.tar.xz
depends: [gtk3, gdk-pixbuf]
---
# Get Package

# Build
# hacky workaround to a chroot command bug
sudo neptune reinstall --y docbook-xml docbook-xsl

mkdir build
cd build
meson --prefix=/usr       \
      --buildtype=release \
      -Dgtk_doc=false     \
      -Dman=false ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
