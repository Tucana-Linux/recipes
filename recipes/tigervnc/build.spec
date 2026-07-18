---
name: tigervnc
version: 1.15.0
src: https://github.com/TigerVNC/tigervnc/archive/refs/tags/v{version}.tar.gz
depends: [fltk, xorg, gnutls, libjpeg-turbo, pixman]
patches:
  - tigervnc-1.15.0-configuration_fixes-1.patch
---
# Get Package

# Build
# fltk fix
sed -i "s/maximize)/::&/"         vncviewer/DesktopWindow.cxx &&
sed -i "/FL_MINOR_VERSION/s/3/4/" CMakeLists.txt
mkdir build
cd build

cmake -G "Unix Makefiles"         \
      -DCMAKE_INSTALL_PREFIX=/usr \
      -DCMAKE_BUILD_TYPE=Release  \
      -Wno-dev ..

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
