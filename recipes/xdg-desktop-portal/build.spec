---
name: xdg-desktop-portal
version: 1.20.4
src: https://github.com/flatpak/xdg-desktop-portal/releases/download/{version}/xdg-desktop-portal-{version}.tar.xz
depends: [rtkit, json-glib, fuse3, gdk-pixbuf, glib, pipewire, systemd]
make_depends: [bubblewrap, python-pytest, umockdev, docbook-xsl, flatpak, git, libportal, meson, dbus-python, dbusmock]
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
