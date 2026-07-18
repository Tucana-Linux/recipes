---
name: blueman
version: 2.4.6
src: https://github.com/blueman-project/blueman/releases/download/{version}/blueman-{version}.tar.gz
depends: [gtk3, network-manager, pycairo, pygobject3, pulseaudio, cython, glib, bluez]
---
# Get Package

# Build
export PATH=$PATH:/usr/sbin
  sed -i '/^dbusdir =/ s/sysconfdir/datadir/' data/configs/Makefile.{am,in}

./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
