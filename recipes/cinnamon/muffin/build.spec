---
name: muffin
version: 6.2.0
src: https://github.com/linuxmint/muffin/archive/{version}.tar.gz
depends: [xwayland, cinnamon-desktop, gobject-introspection, graphene, libcanberra, libinput, libSM, libxkbcommon, pipewire, startup-notification, zenity]
---
# Get Package

# Build

mkdir cbuild
cd cbuild

meson setup --prefix=/usr --buildtype=release

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
