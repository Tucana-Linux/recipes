---
name: appstream-qt5
version: 1.0.0
src: https://www.freedesktop.org/software/appstream/releases/AppStream-{version}.tar.xz
depends: [appstream, qt5]
make_depends: [appstream, qt5]
---
#NLFS

# Get Package

# Build

mkdir abuild
cd abuild

meson setup --prefix=/usr --buildtype=release -Dapidocs=false -Dqt5=true ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
