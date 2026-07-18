---
name: v4l-utils
version: 1.32.0
src: https://www.linuxtv.org/downloads/v4l-utils/v4l-utils-{version}.tar.xz
depends: [llvm, alsa-lib, glu, libjpeg-turbo, sdl2]
make_depends: [qt5]
---
# Get Package

# Build
mkdir build
cd build

meson setup --prefix=/usr --buildtype=release -Ddoxygen-doc=disabled -Dgconv=disabled ..

# Install
sudo DESTDIR=$PKG_DIR ninja install
sudo ninja install
