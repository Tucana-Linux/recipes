---
name: xfdesktop
version: 4.20.1
src: https://archive.xfce.org/src/xfce/xfdesktop/4.20/xfdesktop-{version}.tar.bz2
depends: [libxfce4windowing, exo, libwnck, libnotify, startup-notification]
---
# Get Package

# Build
autoreconf -fi
./configure --prefix=/usr --disable-debug LIBS="-lxfce4util"

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
