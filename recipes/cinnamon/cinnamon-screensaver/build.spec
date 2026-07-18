---
name: cinnamon-screensaver
version: 5.8.0
src: https://github.com/linuxmint/cinnamon-screensaver/archive/{version}.tar.gz
depends: [accounts-service, cinnamon-desktop, libgnomekbd, pycairo, pygobject3]
make_depends: [xdotool]
---
# Get Package

# Build

mkdir cbuild
cd cbuild

meson setup --prefix=/usr --buildtype=release

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install

rm -r *
