---
name: dbus
version: 1.16.2
src: https://dbus.freedesktop.org/releases/dbus/dbus-{version}.tar.xz
depends: [glibc, systemd, expat]
make_depends: [meson, ninja, systemd]
---
# Get Package

# Build
mkdir build
cd build
meson setup --prefix=/usr --buildtype=release ..

ninja

# Install
sudo DESTDIR=$PKG_DIR ninja install
sudo ninja install

chown -v root:messagebus $PKG_DIR/usr/libexec/dbus-daemon-launch-helper &&
chmod -v      4750       $PKG_DIR/usr/libexec/dbus-daemon-launch-helper
