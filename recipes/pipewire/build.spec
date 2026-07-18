---
name: pipewire
version: 1.6.3
src: https://github.com/PipeWire/pipewire/archive/{version}/pipewire-{version}.tar.gz
depends: [rtkit, wireplumber, bluez, ffmpeg, gstreamer, gst-plugins-base, libva, pulseaudio, sbc, sdl2, v4l-utils]
make_depends: [rtkit, wireplumber, bluez, ffmpeg, gstreamer, gst-plugins-base, libva, pulseaudio, sbc, sdl2, v4l-utils, webrtc-audio-processing]
---
# Pipewire didn't change the version number in the directory?

# Get Package

# Build

mkdir build
cd build

meson setup --prefix=/usr --buildtype=release -Dsession-managers="[]" ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
