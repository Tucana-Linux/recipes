---
name: gnome-software
version: 50.1
src: https://download.gnome.org/sources/gnome-software/{major}/gnome-software-{version}.tar.xz
depends: [packagekit, appstream, gnome-online-accounts, gsettings-desktop-schemas, gtk4, libadwaita, libsoup3, libsoup, flatpak, fwupd, xmlb, libunwind]
---
# Get Package

# Build

mkdir build &&
cd    build &&
# For some reason this app has to be compiled with Soup 2, otherwise it throws an error about the app being compiled with both soup2 & soup3 (might just be after upgrading)
meson setup --prefix=/usr --buildtype=release -Dpackagekit=false .. 

ninja 

# Install
ninja install
DESTDIR=$PKG_DIR ninja install

sudo 

rm -rf $DIR
