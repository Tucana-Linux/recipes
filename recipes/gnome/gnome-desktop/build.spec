---
name: gnome-desktop
version: 44.5
src: https://download.gnome.org/sources/gnome-desktop/{major}/gnome-desktop-{version}.tar.xz
depends: [gsettings-desktop-schemas, gtk3, gtk4, iso-codes, libseccomp, systemd, bubblewrap, xkeyboard-config, itstool]
---
# Get Package

# Build

mkdir build &&
cd    build &&

meson --prefix=/usr                 \
      --buildtype=release           .. \

ninja 

# Install
ninja install
DESTDIR=$PKG_DIR ninja install

sudo
