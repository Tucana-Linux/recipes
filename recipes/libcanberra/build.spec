---
name: libcanberra
version: 0.30
src: https://0pointer.de/lennart/projects/libcanberra/libcanberra-{version}.tar.xz
depends: [libvorbis, alsa-lib, gstreamer, gtk3, gtk2, pulseaudio, libtool]
patches:
  - libcanberra-0.30-wayland-1.patch
---
# Get Package

# Build

./configure --prefix=/usr --disable-oss

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
