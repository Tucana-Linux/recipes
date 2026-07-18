---
name: alsa-utils
version: 1.2.15.2
src: https://www.alsa-project.org/files/pub/utils/alsa-utils-{version}.tar.bz2
depends: [fftw]
make_depends: [xmlto, python-docutils]
---
# Get Package

# Build

./configure --disable-alsaconf \
            --with-curses=ncursesw

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
