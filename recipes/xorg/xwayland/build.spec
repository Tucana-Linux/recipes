---
name: xwayland
version: 24.1.9
src: https://www.x.org/pub/individual/xserver/xwayland-{version}.tar.xz
depends: [libxcvt, pixman, wayland-protocols, base-fonts, libepoxy, libtirpc, mesa]
---
# Get Package

# Build
sed -i '/install_man/,$d' meson.build
mkdir build
cd build

meson --prefix=/usr         \
      -Dxkb_output_dir=/var/lib/xkb \
      ..       

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
