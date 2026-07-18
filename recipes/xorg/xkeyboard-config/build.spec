---
name: xkeyboard-config
version: 2.47
src: https://www.x.org/pub/individual/data/xkeyboard-config/xkeyboard-config-{version}.tar.xz
depends: [xorg-libs]
---
# Get Package

# Build

mkdir build &&
cd    build &&

meson setup \
   --prefix=/usr \
   --buildtype=release \
   -Dcompat-rules=true \
   -Dxorg-rules-symlinks=true \
   ..

ninja

# Install
DESTDIR=$PKG_DIR ninja install
