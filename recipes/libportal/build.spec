---
name: libportal
version: 0.9.1
src: https://github.com/flatpak/libportal/releases/download/{version}/libportal-{version}.tar.xz
depends: [glib]
patches:
  - libportal-0.9.1-qt6.9_fixes-1.patch
---
# Get Package

# Build

mkdir build
cd build

meson setup --prefix=/usr --buildtype=release -Ddocs=false ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
