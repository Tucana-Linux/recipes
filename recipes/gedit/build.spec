---
name: gedit
version: 48.1
src: https://download.gnome.org/sources/gedit/{major}/gedit-{version}.tar.xz
depends: [gsettings-desktop-schemas, libgedit-gtksourceview, itstool, libpeas, gspell, gvfs, iso-codes, pygobject3, vala, amtk, tepl]
---
# Get Package

# Build

mkdir gbuild &&
cd    gbuild &&

meson setup --prefix=/usr --buildtype=release -Dgtk_doc=false  ..

ninja

# Install
ninja install && DESTDIR=$PKG_DIR ninja install

sudo
