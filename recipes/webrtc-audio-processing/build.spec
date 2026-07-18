---
name: webrtc-audio-processing
version: 1.3
src: https://gitlab.freedesktop.org/pulseaudio/webrtc-audio-processing/-/archive/v{version}/webrtc-audio-processing-v{version}.tar.gz
depends: [abseil-cpp]
patches:
  - 0001-Fix-compilation-with-GCC-15.patch
---
#HOLD_TUCANA

# 1.3 for most things, nothing needs 2 yet

# Get Package

# Build
mkdir build
cd build

meson setup --prefix=/usr --buildtype=release ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
