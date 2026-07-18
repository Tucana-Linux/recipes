---
name: vpl-gpu-rt
version: 25.4.6
src: https://github.com/intel/vpl-gpu-rt/archive/refs/tags/intel-onevpl-{version}.tar.gz
depends: [glibc, intel-media-driver, libdrm, libva]
make_depends: [cmake]
---
# Get Package

# Build

export CFLAGS+=' -DNDEBUG'
export CXXFLAGS+='-DNDEBUG'

mkdir build
cd build
cmake \
  -DCMAKE_INSTALL_PREFIX=/usr \
  -DCMAKE_BUILD_TYPE=Release \
  -DBUILD_TESTS=OFF \
  -DMFX_ENABLE_AENC=ON \
  ..

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
