---
name: libdrm
version: 2.4.131
src: https://dri.freedesktop.org/libdrm/libdrm-{version}.tar.xz
depends: [xorg-libs]
---
# Get Package

# Build
mkdir build
cd build

meson --prefix=/usr \
      --buildtype=release   \
      -Dudev=true           \
      -Dvalgrind=disabled 

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
