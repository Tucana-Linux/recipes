---
name: ddccontrol
version: 1.0.3
src: https://github.com/ddccontrol/ddccontrol/archive/{version}.tar.gz
depends: [ddccontrol-db, pciutils]
make_depends: [intltool, check, perl-xml-parser]
---
# Get Package

# Build
./autogen.sh
./configure --prefix=/usr --disable-gnome-applet

make 

# Install
sudo make DESTDIR=$PKG_DIR install
mv $PKG_DIR/usr/etc/dbus-1/* $PKG_DIR/usr/share/dbus-1
