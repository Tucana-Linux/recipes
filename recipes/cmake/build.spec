---
name: cmake
version: 4.3.1
src: https://cmake.org/files/v4.3/cmake-{version}.tar.gz
depends: [libuv, curl, libarchive, nghttp2]
---
# Get Package

# Build

sed -i '/"lib64"/s/64//' Modules/GNUInstallDirs.cmake
./bootstrap --prefix=/usr        \
            --system-libs        \
            --mandir=/share/man  \
            --no-system-jsoncpp  \
            --no-system-librhash \
            --no-system-cppdap   \
            --docdir=/share/doc/cmake-$PKG_VER

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
