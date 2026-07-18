---
name: libnma
version: 1.10.6
src: https://download.gnome.org/sources/libnma/1.10/libnma-{version}.tar.xz
depends: [gcr, gtk3, gtk4, iso-codes, network-manager, vala]
---
# Get Package

# Build

mkdir build &&
cd    build &&

meson --prefix=/usr                             \
      --buildtype=release                       \
      -Dgtk_doc=true                           \
      -Dlibnma_gtk4=true                        \
      -Dmobile_broadband_provider_info=false .. &&

ninja

# Install
ninja install && DESTDIR=$PKG_DIR ninja install
