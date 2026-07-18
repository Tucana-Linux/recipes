---
name: libaccounts-qt
version: 1.17
src: https://gitlab.com/accounts-sso/libaccounts-qt/-/archive/VERSION_{version}/libaccounts-qt-VERSION_{version}.tar.gz
depends: [libaccounts-glib, glib, qt6]
---
#ARCH_PKG=libaccounts-qt
#ARCH_VAR=pkgver

# Get Package

# Build

qmake6 PREFIX=/usr LIBDIR=/usr/lib

make 

# Install
sudo make INSTALL_ROOT=$PKG_DIR install
sudo make install
