---
name: mutter
version: 50.0
src: https://download.gnome.org/sources/mutter/$(echo {version} | cut -c-2)/mutter-{version}.tar.xz
depends: [libdisplay-info, gnome-settings-daemon, graphene, libxcvt, libxkbcommon, pipewire, zenity, desktop-file-utils, gobject-introspection, startup-notification, sysprof, libinput, wayland-protocols, xwayland, gtk3]
---
# Get Package

# Build
mkdir build &&
cd    build &&

meson setup --prefix=/usr --buildtype=release -Dtests=disabled -Dbash_completion=false .. &&

ninja

# Install
ninja install && DESTDIR=$PKG_DIR ninja install
