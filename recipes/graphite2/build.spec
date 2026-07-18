---
name: graphite2
version: 1.3.14
src: https://github.com/silnrsi/graphite/releases/download/{version}/graphite2-{version}.tgz
depends: [libgcc]
---
# Get Package

# Build

sed -i '/cmptest/d' tests/CMakeLists.txt
mkdir build &&
cd    build &&

cmake -DCMAKE_INSTALL_PREFIX=/usr .. 

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
