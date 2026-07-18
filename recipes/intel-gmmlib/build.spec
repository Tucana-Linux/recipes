---
name: intel-gmmlib
version: 22.10.0
src: https://github.com/intel/gmmlib/archive/refs/tags/intel-gmmlib-{version}.tar.gz
---
# Get Package

# Build

mkdir build &&
cd    build &&

cmake -DCMAKE_INSTALL_PREFIX=/usr   \
      -DBUILD_TYPE=Release          \
      -DCMAKE_POLICY_VERSION_MINIMUM=3.5 \
      -Wno-dev ..    

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
