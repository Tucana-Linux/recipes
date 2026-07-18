---
name: brotli
version: 1.2.0
src: https://github.com/google/brotli/archive/v{version}/brotli-{version}.tar.gz
---
# Get Package

# Build
sed -i 's@-R..libdir.@@' scripts/*.pc.in
mkdir out &&
cd    out &&

cmake -DCMAKE_INSTALL_PREFIX=/usr \
      -DCMAKE_BUILD_TYPE=Release  \
      ..

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
