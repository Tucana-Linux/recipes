---
name: pulseaudio
version: 17.0
src: https://www.freedesktop.org/software/pulseaudio/releases/pulseaudio-{version}.tar.xz
depends: [wireplumber, libsndfile, alsa-lib, dbus, glib, libcap, xorg-libs, speex]
---
# Get Package

# Build

mkdir build &&
cd    build &&

meson setup --prefix=/usr       \
      --buildtype=release \
      -Ddatabase=gdbm     \
      -Ddoxygen=false    ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
rm -vf $PKG_DIR/etc/xdg/autostart/pulseaudio.desktop         &&
rm -vf $PKG_DIR/etc/xdg/Xwayland-session.d/00-pulseaudio-x11 &&
sed -e '$a autospawn = no' -i $PKG_DIR/etc/pulse/client.conf
