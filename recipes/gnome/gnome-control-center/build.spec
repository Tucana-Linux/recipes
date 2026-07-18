---
name: gnome-control-center
version: 49.4
src: https://download.gnome.org/sources/gnome-control-center/$(echo {version} | cut -c-2)/gnome-control-center-{version}.tar.xz
depends: [cups-pk-helper, bolt, ibus, accounts-service, colord-gtk, gnome-online-accounts, gnome-settings-daemon, gsound, libgtop, libpwquality, mitkrb, shared-mime-info, udisks, cups, samba, gnome-bluetooth, ibus, libhandy, modem-manager, libnma, xorg, gnome-color-manager, gnome-shell, tecla]
---
# Get Package

# Build

mkdir build &&
cd    build &&

meson setup --prefix=/usr --buildtype=release .. &&

ninja 

# Install
ninja install && DESTDIR=$PKG_DIR ninja install
