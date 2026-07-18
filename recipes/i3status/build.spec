---
name: i3status
version: 2.15
src: https://i3wm.org/i3status/i3status-{version}.tar.xz
depends: [pulseaudio, libnl, alsa-lib]
---
# Get Package

# Build

mkdir build
cd build

meson --prefix=/usr ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
