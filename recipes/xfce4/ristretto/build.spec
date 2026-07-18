---
name: ristretto
version: 0.14.0
src: https://archive.xfce.org/src/apps/ristretto/0.14/ristretto-{version}.tar.xz
depends: [libexif, libxfce4ui, tumbler]
---
# Get Package

# Build
mkdir build
cd build
meson setup --prefix=/usr  ..

ninja

# Install
sudo DESTDIR=$PKG_DIR ninja install
sudo ninja install
