---
name: gnome-nettool
version: 42.0
src: https://download.gnome.org/sources/gnome-nettool/{major}/gnome-nettool-{version}.tar.xz
depends: [gtk3, itstool, libgtop]
patches:
  - gnome-nettool-$PKG_VER-ping_and_netstat_fixes-1.patch
---
# Get Package

# Build
sed -i '/merge_file/s/(.*/(/' data/meson.build
mkdir build &&
cd    build &&

meson setup --prefix=/usr --buildtype=release  &&

ninja

# Install
ninja install && DESTDIR=$PKG_DIR ninja install
