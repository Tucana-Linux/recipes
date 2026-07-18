---
name: freerdp
version: 3.22.0
src: https://github.com/freerdp/freerdp/archive/{version}/freerdp-{version}.tar.gz
depends: [webkitgtk, fuse3, xorg, pulseaudio, alsa-lib, icu, libjpeg-turbo, ffmpeg, libusb, cups, libxkbcommon, sdl2_ttf]
make_depends: [pkcs11-helper]
---
#NLFS

# Get Package

# Build
mkdir build
cd build

cmake -DCMAKE_INSTALL_PREFIX=/usr -Wno-dev -DWITH_DSP_FFMPEG=ON -DWITH_FFMPEG=ON -DWITH_JPEG=ON -DWITH_MANPAGES=OFF ..

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
