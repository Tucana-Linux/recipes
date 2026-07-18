---
name: brasero
version: 3.12.3
src: https://download.gnome.org/sources/brasero/3.12/brasero-{version}.tar.xz
depends: [gst-plugins-base, itstool, libcanberra, libnotify, gobject-introspection, tinysparql, totem-pl-parser, dvdrw-tools, gvfs]
make_depends: [intltool]
patches:
  - brasero-3.12.3-upstream_fixes-1.patch
---
# Get Package

# GCC 14 patch

# Build
./configure --prefix=/usr                \
            --enable-compile-warnings=no \
            --enable-cxx-warnings=no  

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
