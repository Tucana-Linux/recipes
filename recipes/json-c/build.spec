---
name: json-c
version: 0.18
src: https://s3.amazonaws.com/json-c_releases/releases/json-c-{version}.tar.gz
make_depends: [cmake]
---
#ARCH_PKG=json-c
#ARCH_VAR=pkgver

# Get Package

# Build

mkdir build &&
cd    build &&

cmake -DCMAKE_INSTALL_PREFIX=/usr \
      -DCMAKE_BUILD_TYPE=Release  \
      -DBUILD_STATIC_LIBS=OFF     \
      .. 

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
