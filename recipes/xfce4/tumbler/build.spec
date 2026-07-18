---
name: tumbler
version: 4.21.1
src: https://archive.xfce.org/src/xfce/tumbler/4.21/tumbler-{version}.tar.xz
depends: [glib]
---
# Get Package

# Build
mkdir build
cd build
meson setup --prefix=/usr ..

ninja

# Install
sudo DESTDIR=$PKG_DIR ninja install
sudo ninja install
