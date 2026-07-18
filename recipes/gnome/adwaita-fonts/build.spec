---
name: adwaita-fonts
version: 50.0
src: https://download.gnome.org/sources/adwaita-fonts/{major}/adwaita-fonts-{version}.tar.xz
depends: [fontconfig]
---
# Get Package

# Build

mkdir -p $PKG_DIR/usr/share/fonts
cd $PKG_DIR/usr/share/fonts
tar -xvf /blfs/builds/$TAR
cd -

# Install

sudo
