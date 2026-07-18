---
name: nautilus
version: 49.4
src: https://download.gnome.org/sources/nautilus/{major}/nautilus-{version}.tar.xz
depends: [bubblewrap, gexiv2, gnome-autoar, gnome-desktop, libhandy, libnotify, libseccomp, localsearch, desktop-file-utils, exempi, gobject-introspection, gst-plugins-base, libexif, libportal, gtk4, libadwaita, libcloudproviders, libstemmer, libadwaita, libheif]
---
# Get Package

# Build
mkdir build &&
cd    build &&

meson setup --prefix=/usr       \
      --buildtype=release \
      -Dselinux=false     \
      -Dpackagekit=false  \
      ..

ninja 

# Install
ninja install
DESTDIR=$PKG_DIR ninja install

sudo
