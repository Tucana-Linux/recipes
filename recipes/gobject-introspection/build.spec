---
name: gobject-introspection
version: 1.86.0
src: https://download.gnome.org/sources/gobject-introspection/1.86/gobject-introspection-{version}.tar.xz
depends: [glib]
---
# Get Package

# Build
sed -e '/import MSVC/d' -e 's/isinstance.*MSVCCompiler)/False/' -i giscanner/ccompiler.py
mkdir build
cd build

meson setup --prefix=/usr --buildtype=release ..
ninja
ninja test

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
