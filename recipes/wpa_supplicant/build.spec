---
name: wpa_supplicant
version: 2.11
src: https://w1.fi/releases/wpa_supplicant-{version}.tar.gz
depends: [libnl, desktop-file-utils, libxml2]
patches:
  - 0007-nl80211-add-extra-ies-only-if-allowed-by-driver.patch
---
# Get Package

# Build
# Fix broadcom-wl
cp ../.config wpa_supplicant/.config

cat >> wpa_supplicant/.config << "EOF"
CONFIG_CTRL_IFACE_DBUS=y
CONFIG_CTRL_IFACE_DBUS_NEW=y
CONFIG_CTRL_IFACE_DBUS_INTRO=y
EOF

cd wpa_supplicant &&
make BINDIR=/usr/sbin LIBDIR=/usr/lib 

# Install
mkdir -p $PKG_DIR/usr/sbin
mkdir -p $PKG_DIR/usr/share/man/man8/
mkdir -p $PKG_DIR/usr/share/man/man5/
mkdir -p $PKG_DIR/usr/share/dbus-1/system-services/
mkdir -p $PKG_DIR/etc/dbus-1/system.d
install -vD -m755 wpa_{cli,passphrase,supplicant} $PKG_DIR/usr/sbin/ &&
install -vD -m644 doc/docbook/wpa_supplicant.conf.5 $PKG_DIR/usr/share/man/man5/ &&
install -vD -m644 doc/docbook/wpa_{cli,passphrase,supplicant}.8 $PKG_DIR/usr/share/man/man8/
install -vD -m644 dbus/fi.w1.wpa_supplicant1.service \
                 $PKG_DIR/usr/share/dbus-1/system-services/ &&
install -v -d -m755 $PKG_DIR/etc/dbus-1/system.d &&
install -v -m644 dbus/dbus-wpa_supplicant.conf \
                 $PKG_DIR/etc/dbus-1/system.d/wpa_supplicant.conf
mkdir -p $PKG_DIR/usr/lib/systemd/system
install -v -m644 systemd/*.service $PKG_DIR/usr/lib/systemd/system/

update-desktop-database -q

sudo
