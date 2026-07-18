---
name: appstream
version: 1.1.2
src: https://www.freedesktop.org/software/appstream/releases/AppStream-{version}.tar.xz
depends: [libfyaml, xmlb, glib, librsvg, libyaml]
make_depends: [libfyaml, gperf, libstemmer, qt6]
---
#NLFS

# Get Package

# Build

mkdir abuild
cd abuild

meson setup --prefix=/usr --buildtype=release -Dapidocs=false -Dqt=true ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
