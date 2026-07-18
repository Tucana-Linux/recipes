---
name: rofi
version: 2.0.0
src: https://github.com/davatorium/rofi/releases/download/{version}/rofi-{version}.tar.xz
depends: [librsvg, startup-notification, libxkbcommon, xcb-util-cursor, xcb-util-wm, xcb-xrm]
---
# Get Package

# Build
mkdir build
cd build

meson setup --prefix=/usr

ninja

# Install
sudo DESTDIR=$PKG_DIR ninja install
sudo ninja install
