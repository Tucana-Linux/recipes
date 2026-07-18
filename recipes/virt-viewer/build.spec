---
name: virt-viewer
version: 11.0
src: https://releases.pagure.org/virt-viewer/virt-viewer-{version}.tar.xz
depends: [spice-gtk, vte]
patches:
  - virt-viewer.patch
---
#NLFS

# Get Package

# Build
mkdir build
cd build

meson --prefix=/usr ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
