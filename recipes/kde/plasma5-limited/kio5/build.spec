---
name: kio5
version: 5.115
src: https://download.kde.org/stable/frameworks/{version}/kio-{version}.0.tar.xz
depends: [qt5, libxslt, kbookmarks5, kded5, kjobwidgets5, ktextwidgets5, kwallet5, solid5]
---
# Get Package

# Build

mkdir build
cd build

cmake -DCMAKE_INSTALL_PREFIX=/usr \
      -DCMAKE_BUILD_TYPE=Release         \
      -DBUILD_TESTING=OFF                \
      -DKF6_COMPAT_BUILD=ON              \
      -Wno-dev ..

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
