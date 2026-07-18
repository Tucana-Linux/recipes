---
name: gegl
version: 0.4.70
src: https://download.gimp.org/pub/gegl/0.4/gegl-{version}.tar.xz
depends: [librsvg, babl, json-glib, libjpeg-turbo, libpng]
---
# Get Package

# Build
dot -c
mkdir build
cd build

rm -f /usr/lib/gegl-0.4/vector-fill.so
meson setup --prefix=/usr --buildtype=release ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
