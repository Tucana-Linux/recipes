---
name: avahi
version: 0.8
src: https://github.com/lathiat/avahi/releases/download/v{version}/avahi-{version}.tar.gz
depends: [gtk2, gtk3, libdaemon, gobject-introspection, glib, libevent, qt5]
make_depends: [libevent]
patches:
  - avahi-$PKG_VER-ipv6_race_condition_fix-1.patch
---
# Get Package

# Build

sed -i '426a if (events & AVAHI_WATCH_HUP) { \
client_free(c); \
return; \
}' avahi-daemon/simple-protocol.c

./configure \
    --prefix=/usr        \
    --sysconfdir=/etc    \
    --localstatedir=/var \
    --disable-static     \
    --disable-mono       \
    --disable-monodoc    \
    --disable-python     \
    --disable-qt3        \
    --disable-qt4        \
    --enable-core-docs   \
    --with-distro=none   \
    --enable-compat-howl \
    --enable-compat-libdns_sd \
    --with-dbus-system-address='unix:path=/run/dbus/systemd_bus_socket'

make 

# Install
sudo make DESTDIR=$PKG_DIR install

sudo make install
