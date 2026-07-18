---
name: libtiff
version: 4.7.1
src: https://download.osgeo.org/libtiff/tiff-{version}.tar.gz
---
# Get Package

# Build
mkdir -p libtiff-build &&
cd       libtiff-build &&

cmake -DCMAKE_INSTALL_PREFIX=/usr  -DCMAKE_POLICY_VERSION_MINIMUM=3.5 ..

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
