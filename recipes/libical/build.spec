---
name: libical
version: 3.0.20
src: https://github.com/libical/libical/releases/download/v{version}/libical-{version}.tar.gz
depends: [icu, libxml2, glib, berkeley-db, glibc]
make_depends: [cmake]
---
# Get Package

# Build

mkdir build
cd build
cmake -DCMAKE_INSTALL_PREFIX=/usr  \
      -DCMAKE_BUILD_TYPE=Release   \
      -DSHARED_ONLY=yes            \
      -DICAL_BUILD_DOCS=false      \
      -DGOBJECT_INTROSPECTION=true \
      -DICAL_GLIB_VAPI=true        \
      ..
# Inconsistent faliure with parallel-build
make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
