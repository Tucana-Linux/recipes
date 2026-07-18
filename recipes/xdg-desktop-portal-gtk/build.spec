---
name: xdg-desktop-portal-gtk
version: 1.15.3
src: https://github.com/flatpak/xdg-desktop-portal-gtk/releases/download/{version}/xdg-desktop-portal-gtk-{version}.tar.xz
depends: [gnome-desktop, gsettings-desktop-schemas, gtk3, xdg-desktop-portal]
make_depends: [evince, flatpak, git]
---
# Get Package

# Build

mkdir build
cd build

meson setup --prefix=/usr --buildtype=release ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
