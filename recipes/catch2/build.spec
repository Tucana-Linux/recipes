---
name: catch2
version: 3.14.0
src: https://github.com/catchorg/Catch2/archive/refs/tags/v{version}.tar.gz
depends: [python]
---
# Get Package

# Build

mkdir build
cd build

cmake -DCMAKE_INSTALL_PREFIX=/usr \
      -DCATCH_BUILD_EXAMPLES=OFF \
      -DCATCH_ENABLE_COVERAGE=OFF \
      -DCATCH_ENABLE_WERROR=OFF \
      -DBUILD_TESTING=ON \
      -DCATCH_DEVELOPMENT_BUILD=ON \
      -DBUILD_SHARED_LIBS=ON \
      -Wno-dev -G Ninja ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
