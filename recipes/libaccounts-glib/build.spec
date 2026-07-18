---
name: libaccounts-glib
version: 1.27
src: https://gitlab.com/accounts-sso/libaccounts-glib/-/archive/VERSION_{version}/libaccounts-glib-VERSION_{version}.tar.gz
depends: [glib, sqlite, libxml2]
make_depends: [pygobject3, python-packaging, vala, check, gobject-introspection, gtk-doc]
---
#ARCH_PKG=libaccounts-glib
#ARCH_VAR=pkgver

# Get Package

# Build

mkdir build
cd build

meson setup -Dprefix=/usr --buildtype=release

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
