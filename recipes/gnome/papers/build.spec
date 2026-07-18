---
name: papers
version: 50.1
src: https://download.gnome.org/sources/papers/{major}/papers-{version}.tar.xz
depends: [djvulibre, cairo, dconf, exempi, libgcc, gdk-pixbuf, libarchive, nautilus, libspelling, gtksourceview, libtiff, pango, poppler, gtk4, libadwaita]
make_depends: [rustc, blueprint-compiler, appstream]
---
# Get Package

# Build

mkdir build &&
cd    build &&

meson setup --prefix=/usr --buildtype=release ..

ninja 

# Install
ninja install
DESTDIR=$PKG_DIR ninja install

sudo
