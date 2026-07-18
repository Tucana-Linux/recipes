---
name: libgedit-gfls
version: 0.2.1
src: https://download.gnome.org/sources/libgedit-gfls/0.2/libgedit-gfls-{version}.tar.xz
depends: [glib]
make_depends: [gobject-introspection]
---
# Get Package

# Build

mkdir gbuild
cd gbuild

meson setup --prefix=/usr       \
            --buildtype=release \
            -D gtk_doc=false    \
            ..   

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
