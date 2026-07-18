---
name: pavucontrol
version: 6.2
src: https://freedesktop.org/software/pulseaudio/pavucontrol/pavucontrol-{version}.tar.xz
depends: [gtkmm4, glibmm, json-glib, libcanberra, libsigc++2, pulseaudio]
make_depends: [lynx, gtkmm4, glibmm, json-glib, libcanberra, libsigc++2, pulseaudio]
---
# Get Package

# Build
mkdir build
cd build

meson setup --prefix=/usr --buildtype=release ..

ninja

# Install
DESTDIR=$PKG_DIR ninja install
ninja install
