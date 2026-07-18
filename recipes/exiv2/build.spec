---
name: exiv2
version: 0.28.8
src: https://github.com/Exiv2/exiv2/archive/v{version}/exiv2-{version}.tar.gz
depends: [brotli, curl, inih]
make_depends: [cmake]
---
# Get Package

# Build
mkdir build
cd build

cmake -DCMAKE_INSTALL_PREFIX=/usr  \
      -DCMAKE_BUILD_TYPE=Release   \
      -DEXIV2_ENABLE_VIDEO=yes     \
      -DEXIV2_ENABLE_WEBREADY=yes  \
      -DEXIV2_ENABLE_CURL=yes      \
      -DEXIV2_BUILD_SAMPLES=no     \
      -G "Unix Makefiles" ..

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
