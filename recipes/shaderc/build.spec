---
name: shaderc
version: 2026.1
src: https://github.com/google/shaderc/archive/v{version}/shaderc-{version}.tar.gz
depends: [spirv-tools, glslang]
make_depends: [spirv-headers, cmake]
---
# Get Package

# Build

# Allow build with system shaderc and glslang (LFS)
sed '/build-version/d'   -i glslc/CMakeLists.txt            &&
sed '/third_party/d'     -i CMakeLists.txt                  &&
sed 's|SPIRV|glslang/&|' -i libshaderc_util/src/compiler.cc &&

echo "\"$PKG_VER\"" > glslc/src/build-version.inc

mkdir build
cd build
cmake -D CMAKE_INSTALL_PREFIX=/usr \
      -D CMAKE_BUILD_TYPE=Release  \
      -D SHADERC_SKIP_TESTS=ON     \
      -G Ninja ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
