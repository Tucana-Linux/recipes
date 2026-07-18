---
name: yamlcpp
version: 0.8.0
src: https://github.com/jbeder/yaml-cpp/archive/refs/tags/{version}.tar.gz
---
# Get Package

# Build
mkdir build
cd build
cmake -DCMAKE_INSTALL_PREFIX=/usr -Wno-dev -DBUILD_SHARED_LIBS=ON  -DYAML_BUILD_SHARED_LIBS=ON  -DCMAKE_BUILD_TYPE=Release ..

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
