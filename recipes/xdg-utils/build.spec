---
name: xdg-utils
version: 1.2.1
src: https://gitlab.freedesktop.org/xdg/xdg-utils/-/archive/v{version}/xdg-utils-v{version}.tar.gz
depends: [xmlto, dbus]
make_depends: [lynx]
---
# Get Package

# Build

./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
