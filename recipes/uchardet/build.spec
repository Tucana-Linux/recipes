---
name: uchardet
version: 0.0.8
src: https://www.freedesktop.org/software/uchardet/releases/uchardet-{version}.tar.xz
depends: [libgcc]
---
# Get Package

# Build

mkdir build
cd build

cmake -DCMAKE_INSTALL_PREFIX=/usr \
      -DBUILD_STATIC=OFF          \
      -Wno-dev ..  

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
