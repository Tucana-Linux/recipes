---
name: gcr
version: 3.41.2
src: https://download.gnome.org/sources/gcr/3.41/gcr-{version}.tar.xz
depends: [glib, libgcrypt, p11-kit, gnupg, gtk3, libsecret, libxslt, vala]
---
# Get Package

# Build

sed -i 's:"/desktop:"/org:' schema/*.xml
mkdir build &&
cd    build &&

meson setup --prefix=/usr --buildtype=release -Dgtk_doc=false .. 

ninja 

# Install
ninja install
DESTDIR=$PKG_DIR ninja install
