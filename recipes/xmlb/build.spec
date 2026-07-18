---
name: xmlb
version: 0.3.25
src: https://github.com/hughsie/libxmlb/releases/download/{version}/libxmlb-{version}.tar.xz
depends: [libstemmer, xz, zstd, glib]
---
# Get Package

# Build

mkdir build
cd build

meson --prefix=/usr -Dstemmer=true -Dgtkdoc=false ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
