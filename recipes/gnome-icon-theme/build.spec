---
name: gnome-icon-theme
version: 3.12.0
src: https://download.gnome.org/sources/gnome-icon-theme/3.12/gnome-icon-theme-{version}.tar.xz
---
#NO_CURRENCY

# Get Package

# Build

./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install

sudo
