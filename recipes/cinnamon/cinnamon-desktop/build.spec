---
name: cinnamon-desktop
version: 6.2.0
src: https://github.com/linuxmint/cinnamon-desktop/archive/{version}.tar.gz
depends: [accounts-service, gtk3, pulseaudio, libxkbfile]
patches:
  - config.patch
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
