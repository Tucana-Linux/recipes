---
name: libxfce4util
version: 4.20.1
src: https://archive.xfce.org/src/xfce/libxfce4util/4.20/libxfce4util-{version}.tar.bz2
depends: [glib]
make_depends: [vala, gobject-introspection]
---
# Get Package

# Build
autoreconf -fiv
./configure --prefix=/usr --enable-maintainer-mode --disable-debug --sysconfdir=/etc --localstatedir=/var

make
make check
# Install
sudo DESTDIR=$PKG_DIR make install
sudo make install
