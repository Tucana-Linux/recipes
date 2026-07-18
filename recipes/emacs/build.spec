---
name: emacs
version: 30.2
src: https://gnu.mirror.constant.com/emacs/emacs-{version}.tar.xz
depends: [harfbuzz, giflib, gnutls, jansson, libtiff, imagemagick]
---
# Get Package

# Build

./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install

sudo
