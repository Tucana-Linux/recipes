---
name: mpg123
version: 1.33.4
src: https://downloads.sourceforge.net/mpg123/mpg123-{version}.tar.bz2
depends: [openal, alsa-lib, pulseaudio, sdl, libtool]
---
#ARCH_PKG=mpg123
#ARCH_VAR=pkgver

# Get Package

# Build

./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
