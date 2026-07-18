---
name: nlohmann-json
version: 3.12.0
src: https://github.com/nlohmann/json/releases/download/v{version}/json.tar.xz
---
# Get Package

# Build

mkdir build
cd build

cmake -DCMAKE_INSTALL_PREFIX=/usr \
      -DCMAKE_BUILD_TYPE=release \
      -DBUILD_TESTING=OFF \
      -DJSON_BuildTests=OFF \
      -Wno-dev -G Ninja ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
