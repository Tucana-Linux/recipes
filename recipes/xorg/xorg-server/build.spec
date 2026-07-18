---
name: xorg-server
version: 21.1.20
src: https://www.x.org/pub/individual/xserver/xorg-server-{version}.tar.xz
---
# Get Package

# Build

mkdir build
cd build

meson --prefix=/usr --localstatedir=/var -Dsuid_wrapper=true -Dxkb_output_dir=/var/lib/xkb ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
