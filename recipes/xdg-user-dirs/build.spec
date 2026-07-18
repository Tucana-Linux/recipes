---
name: xdg-user-dirs
version: 0.18
src: https://user-dirs.freedesktop.org/releases/xdg-user-dirs-{version}.tar.xz
depends: [bash]
make_depends: [meson, docbook-xsl, libxslt]
---
# Get Package

# Build

meson setup --prefix=/usr --buildtype=release ..

ninja

# Install
sudo DESTDIR=$PKG_DIR ninja install
sudo ninja install
