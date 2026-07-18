---
name: gtk3
version: 3.24.52
src: https://download.gnome.org/sources/gtk/3.24/gtk-{version}.tar.xz
depends: [tinysparql, gdk-pixbuf, libepoxy, adwaita, hicolor-icons, libxkbcommon, sassc, at-spi2-core, gdk-pixbuf, libepoxy, pango, wayland, sassc]
---
#ARCH_PKG=gtk3
#ARCH_VAR=pkgver

# Get Package

# Build
mkdir build
cd build
meson setup --prefix=/usr           \
            --buildtype=release     \
            ..
ninja

# Install
DESTDIR=$PKG_DIR ninja install
ninja install

sudo
