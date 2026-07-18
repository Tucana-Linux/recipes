---
name: gvfs
version: 1.58.1
src: https://download.gnome.org/sources/gvfs/1.58/gvfs-{version}.tar.xz
depends: [gcr-4, dbus, glib, libusb, libsecret, gcr, gtk3, libcdio, libgdata, libgudev, libsoup, systemd, udisks, libarchive, dbus-glib, libmtp, fuse3, libsoup3]
make_depends: [samba]
---
# Get Package

# Build

mkdir build &&
cd    build &&

meson setup --prefix=/usr       \
      --buildtype=release \
      -Dfuse=true        \
      -Dgphoto2=false     \
      -Dafc=false         \
      -Dbluray=false      \
      -Dnfs=false         \
      -Dmtp=true         \
      -Dsmb=true         \
      -Ddnssd=false       \
      -Donedrive=false \
      -Dgoa=true \
      -Dgoogle=false 

ninja

# Install
DESTDIR=/pkgs/gvfs ninja install
