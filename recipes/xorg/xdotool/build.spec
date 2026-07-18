---
name: xdotool
version: 4.20251130.1
src: https://github.com/jordansissel/xdotool/releases/download/v{version}/xdotool-{version}.tar.gz
---
# Get Package

# Build

  make WITHOUT_RPATH_FIX=1 

# Install
sudo make PREFIX=/usr INSTALLMAN=/usr/share/man  DESTDIR=$PKG_DIR install
sudo make prefix=/usr install
