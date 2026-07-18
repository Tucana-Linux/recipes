---
name: ibus
version: 1.5.33
src: https://github.com/ibus/ibus/releases/download/{version}/ibus-{version}.tar.gz
depends: [dconf, iso-codes, vala, gtk2, gtk3, libnotify, gtk4, gobject-introspection, dbus-python, pygobject3]
make_depends: [libdbusmenu]
---
# Get Package

# Build
SAVE_DIST_FILES=1 NOCONFIGURE=1 ./autogen.sh
sed -i 's@/desktop/ibus@/org/freedesktop/ibus@g' \
    data/dconf/org.freedesktop.ibus.gschema.xml
./configure \
            --prefix=/usr              \
            --sysconfdir=/etc          \
            --disable-python2          \
            --disable-emoji-dict       \
            --disable-unicode-dict     \

rm -f tools/main.c 

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make DESTDIR=$PKG_DIR install-pkgconfigDATA
sudo make install
sudo make install-pkgconfigDATA

sudo
