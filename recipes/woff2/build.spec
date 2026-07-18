---
name: woff2
version: 1.0.2
src: https://github.com/google/woff2/archive/v{version}/woff2-{version}.tar.gz
depends: [brotli]
---
# Get Package

# Build

mkdir out                           &&
cd    out                           &&
cmake -DCMAKE_INSTALL_PREFIX=/usr \
      -DCMAKE_BUILD_TYPE=Release ..

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
