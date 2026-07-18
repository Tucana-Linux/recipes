---
name: colord
version: 1.4.8
src: https://www.freedesktop.org/software/colord/releases/colord-{version}.tar.xz
depends: [dbus, glib, lcms, polkit, sqlite, libgudev, libgusb, vala]
patches:
  - https://www.linuxfromscratch.org/patches/blfs/svn/colord-1.4.7-upstream_fixes-1.patch
---
# Get Package

if [[ $PKG_VER == "1.4.7" ]]; then
fi

# Build

if [[ $PKG_VER == "1.4.7" ]]; then
fi
mkdir build
cd build

meson setup ..                 \
      --prefix=/usr            \
      --buildtype=release      \
      -Ddaemon_user=colord     \
      -Dvapi=true              \
      -Dsystemd=true           \
      -Dlibcolordcompat=true   \
      -Dargyllcms_sensor=false \
      -Dbash_completion=false  \
      -Ddocs=false             \
      -Dman=false

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
cp ../postinst $PKG_DIR/postinst
