---
name: android-tools
version: 35.0.2
src: https://github.com/nmeum/android-tools/releases/download/{version}/android-tools-{version}.tar.xz
depends: [protobuf, fmt, zlib, libusb, ncurses, googletest]
make_depends: [protobuf]
patches:
  - android-tools-35.0.2-fix-protobuf-30.0-compilation.patch
---
#NLFS

# Get Package

# Build

mkdir build
cd build
cmake -Dprotobuf_MODULE_COMPATIBLE=ON  -DCMAKE_INSTALL_PREFIX=/usr -DANDROID_TOOLS_LIBUSB_ENABLE_UDEV=ON  -DANDROID_TOOLS_USE_BUNDLED_LIBUSB=ON -DCMAKE_FIND_PACKAGE_PREFER_CONFIG=ON  -DCMAKE_BUILD_TYPE=Release  -G Ninja ..

ninja

# Install
sudo ninja install 
sudo DESTDIR=$PKG_DIR ninja install
