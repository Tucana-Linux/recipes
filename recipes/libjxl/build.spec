---
name: libjxl
version: 0.11.2
src: https://github.com/libjxl/libjxl/archive/v{version}/libjxl-{version}.tar.gz
depends: [brotli, giflib, highway, lcms, libjpeg-turbo, libpng]
make_depends: [gdk-pixbuf, cmake]
---
# Get Package

# Build

mkdir build
cd build

cmake -D CMAKE_INSTALL_PREFIX=/usr             \
      -D CMAKE_BUILD_TYPE=Release              \
      -D BUILD_TESTING=OFF                     \
      -D BUILD_SHARED_LIBS=ON                  \
      -D JPEGXL_ENABLE_SKCMS=OFF               \
      -D JPEGXL_ENABLE_SJPEG=OFF               \
      -D JPEGXL_ENABLE_PLUGINS=ON              \
      -D JPEGXL_INSTALL_JARDIR=/usr/share/java \
      -G Ninja ..   

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install

sudo
