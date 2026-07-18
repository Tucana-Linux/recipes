---
name: libxfce4windowing
version: 4.20.5
src: https://archive.xfce.org/src/xfce/libxfce4windowing/4.20/libxfce4windowing-{version}.tar.bz2
depends: [libdisplay-info, gdk-pixbuf, glib, gtk3, libwnck, libX11, wayland]
make_depends: [libdisplay-info, gobject-introspection, xfce4-dev-tools]
---
# Get Package

# Build

./configure --prefix=/usr --sysconfdir=/etc --enable-x11 --disable-debug

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
