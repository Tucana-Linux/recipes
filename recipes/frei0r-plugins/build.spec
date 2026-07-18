---
name: frei0r-plugins
version: 1.8.0
src: https://files.dyne.org/frei0r/releases/frei0r-plugins-{version}.tar.gz
depends: [gavl]
---
# Get Package

# Build

mkdir build
cd build

cmake -DCMAKE_INSTALL_PREFIX=/usr \
      -DCMAKE_BUILD_TYPE=Release  \
      -Wno-dev ..  

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
