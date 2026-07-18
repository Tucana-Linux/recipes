---
name: gcr-4
version: 4.4.0.1
src: https://download.gnome.org/sources/gcr/$(echo {version} | grep -oE "[0-9+]\.[0-9+]" | head -1)/gcr-{version}.tar.xz
depends: [glib, libgcrypt, gnupg, gobject-introspection, gtk3, libxslt, libsecret, vala]
make_depends: [openssh]
---
# Get Package

# Build

mkdir build &&
cd    build &&

meson setup --prefix=/usr --buildtype=release -Dgtk_doc=false .. 

ninja 

# Install
ninja install
DESTDIR=$PKG_DIR ninja install
