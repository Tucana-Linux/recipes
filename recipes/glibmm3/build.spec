---
name: glibmm3
version: 2.66.5
src: https://download.gnome.org/sources/glibmm/2.66/glibmm-{version}.tar.xz
depends: [glib, libsigc++, gnutls, libxslt]
---
# Only for gtkmm3
#HOLD_TUCANA

# Get Package

# Build

mkdir bld &&
cd    bld &&

meson setup --prefix=/usr --buildtype=release ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
