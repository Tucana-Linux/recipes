---
name: gspell
version: 1.14.3
src: https://download.gnome.org/sources/gspell/1.14/gspell-{version}.tar.xz
depends: [enchant, icu, gtk3, glib, vala]
make_depends: [gtk-doc]
---
# Get Package

# Build

mkdir gbuild
cd gbuild

meson setup --prefix=/usr --buildtype=release -Dgtk_doc=true ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
