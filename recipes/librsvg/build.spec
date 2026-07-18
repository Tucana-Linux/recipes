---
name: librsvg
version: 2.62.1
src: https://download.gnome.org/sources/librsvg/2.62/librsvg-{version}.tar.xz
depends: [cairo, gdk-pixbuf, pango, freetype2]
make_depends: [rustc, cairo, gdk-pixbuf, pango, freetype2, base-fonts, cargo-c]
---
# Get Package

# Build
mkdir build
cd build
meson setup \
      --prefix=/usr \
      --buildtype=release \
      -Ddocs=disabled \
      ..

# Install
sudo DESTDIR=$PKG_DIR ninja install
sudo ninja install

sudo
