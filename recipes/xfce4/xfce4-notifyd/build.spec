---
name: xfce4-notifyd
version: 0.9.7
src: https://archive.xfce.org/src/apps/xfce4-notifyd/0.9/xfce4-notifyd-{version}.tar.bz2
depends: [libnotify, libxfce4ui, xfce4-panel]
---
# Get Package

# Build

./configure --prefix=/usr --sysconfdir=/etc

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
