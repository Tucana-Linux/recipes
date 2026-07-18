---
name: glibmm
version: 2.86.0
src: https://download.gnome.org/sources/glibmm/2.86/glibmm-{version}.tar.xz
depends: [glib, libsigc++, gnutls, libxslt]
---
# This is the newer version of glibmm (4) see note in gtkmm4

# Get Package

# Build

mkdir bld &&
cd    bld &&

meson setup --prefix=/usr --buildtype=release ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
