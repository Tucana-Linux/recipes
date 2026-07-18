---
name: intel-media-driver
version: 26.1.5
src: https://github.com/intel/media-driver/archive/refs/tags/intel-media-{version}.tar.gz
depends: [libva, intel-gmmlib]
---
#CURRENCY_TAG_OVERRIDE

# Get Package

# Build
mkdir build &&
cd    build &&

cmake -DCMAKE_INSTALL_PREFIX=/usr   \
      -DINSTALL_DRIVER_SYSCONF=OFF  \
      -DBUILD_TYPE=Release          \
      -DCMAKE_POLICY_VERSION_MINIMUM=3.5 \
      -DMEDIA_BUILD_FATAL_WARNINGS=OFF \
      -Wno-dev ..

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
