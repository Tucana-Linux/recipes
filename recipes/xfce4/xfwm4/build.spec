---
name: xfwm4
version: 4.20.0
src: https://archive.xfce.org/src/xfce/xfwm4/4.20/xfwm4-{version}.tar.bz2
depends: [libXpresent, libwnck, libxfce4ui, startup-notification, xorg]
---
# Get Package

# Build

./configure --prefix=/usr LIBS="-lxfce4util"

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
