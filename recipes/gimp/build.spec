---
name: gimp
version: 3.1.4
src: https://download.gimp.org/pub/gimp/v3.1/gimp-{version}.tar.xz
depends: [appstream-glib, gegl, gexiv2, glib-networking, gtk3, harfbuzz, libmypaint, librsvg, libtiff, libxml2, lcms, mypaint-brushes, poppler, graphviz, ghostscript, iso-codes, libgudev, pygobject3, xdg-utils, gjs, libjxl]
make_depends: [appstream-glib, gegl, gexiv2, glib-networking, gtk3, harfbuzz, libmypaint, librsvg, libtiff, libxml2, lcms, mypaint-brushes, poppler, graphviz, ghostscript, iso-codes, libgudev, pygobject3, xdg-utils, gjs, libjxl]
---
# Get Package

# Build

# gimp doesn't like other gimp installations? credit: LFS
rm -rf /usr/{lib,share}/gimp/3.0 &&
rm -f  /usr/share/gir-1.0/Gimp-3.0.gir &&
rm -f  /usr/lib/girepository-1.0/Gimp-3.0.typelib &&
rm -f  /usr/lib/libgimp*-3.0.so*
# reregister incase of bad pixbuf upgrade
dot -c 
mkdir gbuild
cd gbuild
meson setup ..                   \
      --prefix=/usr              \
      --buildtype=release        \
      -D headless-tests=disabled
ninja

# Install
sudo DESTDIR=$PKG_DIR ninja install
sudo ninja install
