---
name: grantlee
version: 5.3.1
src: https://github.com/steveire/grantlee/releases/download/v{version}/grantlee-{version}.tar.gz
depends: [qt5]
---
# Get Package

# Build

mkdir build
cd build

cmake -DCMAKE_INSTALL_PREFIX=/usr \
      -DCMAKE_BUILD_TYPE=Release  \
      ..

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
