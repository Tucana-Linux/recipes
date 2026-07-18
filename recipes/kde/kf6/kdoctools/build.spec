---
name: kdoctools
version: 6.14
src: https://download.kde.org/stable/frameworks/{version}/kdoctools-{version}.0.tar.xz
depends: [docbook-xsl, libgcc, glibc, karchive, libxml2, libxslt, qt6]
make_depends: [URI]
---
# Get Package

# Build

mkdir build
cd build
cmake -DCMAKE_INSTALL_PREFIX=/usr \
      -DCMAKE_BUILD_TYPE=Release         \
      -DBUILD_TESTING=OFF                \
      -Wno-dev ..

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
