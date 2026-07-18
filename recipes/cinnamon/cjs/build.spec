---
name: cjs
version: 6.2.0
src: https://github.com/linuxmint/cjs/archive/{version}.tar.gz
depends: [js102, gobject-introspection, gtk3]
---
# Get Package

# Build

mkdir cbuild
cd cbuild

meson setup --prefix=/usr --buildtype=release

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install

rm -r *
