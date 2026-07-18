---
name: kio-extras
version: 25.04.2
src: https://download.kde.org/stable/release-service/{version}/src/kio-extras-{version}.tar.xz
depends: [libproxy, shared-mime-info, kdsoap-ws-discovery-client, kf6, libtirpc, libmtp, samba]
---
# Get Package

# Build

mkdir build
cd build
cmake -DCMAKE_INSTALL_PREFIX=/usr \
      -DCMAKE_BUILD_TYPE=Release         \
      -DBUILD_TESTING=OFF                \
      -Wno-dev ..

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
