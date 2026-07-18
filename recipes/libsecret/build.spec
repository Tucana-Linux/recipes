---
name: libsecret
version: 0.21.7
src: https://download.gnome.org/sources/libsecret/0.21/libsecret-{version}.tar.xz
depends: [gnome-keyring, glib, gobject-introspection, libgcrypt, vala]
---
# Get Package

# Build

mkdir builds
cd builds

meson setup --prefix=/usr       \
            --buildtype=release \
            -Dgtk_doc=false     \
            ..          

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
