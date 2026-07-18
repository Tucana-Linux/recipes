---
name: vlc
version: 3.0.21
src: https://download.videolan.org/vlc/{version}/vlc-{version}.tar.xz
depends: [alsa-lib, dbus, libssh2, v4l-utils, libpng, libtheora, libva, libvorbis, opus, x264, ffmpeg, pulseaudio]
make_depends: [luajit, lua, a52dec]
patches:
  - https://www.linuxfromscratch.org/patches/blfs/svn/vlc-3.0.21-taglib-1.patch
  - https://www.linuxfromscratch.org/patches/blfs/svn/vlc-3.0.21-fedora_ffmpeg7-1.patch
---
# Get Package

# Build

BUILDCC=gcc ./configure --prefix=/usr --disable-libplacebo \

make 

# Install
sudo make  docdir=/usr/share/doc/vlc DESTDIR=$PKG_DIR install
sudo make docdir=/usr/share/doc/vlc  install
