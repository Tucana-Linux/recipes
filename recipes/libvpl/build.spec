---
name: libvpl
version: 2.16.0
src: https://github.com/intel/libvpl/archive/refs/tags/v{version}.tar.gz
depends: [glibc, intel-media-sdk, vpl-gpu-rt]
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
  -DCMAKE_INSTALL_SYSCONFDIR=/etc \
  -DCMAKE_BUILD_TYPE=Release \
  -DBUILD_EXAMPLES=OFF \
  -DBUILD_TESTS=ON \
  -DINSTALL_EXAMPLES="OFF" \
  -DVPL_INSTALL_LICENSEDIR="share/licenses/$PACKAGE" \
  ..

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
