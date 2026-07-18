---
name: dbus-glib
version: 0.114
src: https://dbus.freedesktop.org/releases/dbus-glib/dbus-glib-{version}.tar.gz
depends: [dbus, glib]
---
# Get Package

# Build

./configure --prefix=/usr     \
            --sysconfdir=/etc \
            --disable-static 

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
