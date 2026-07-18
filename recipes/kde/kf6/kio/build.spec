---
name: kio
version: 6.14
src: https://download.kde.org/stable/frameworks/{version}/kio-{version}.0.tar.xz
depends: [acl, libgcc, glibc, karchive, kauth, kbookmarks, kcolorscheme, kcompletion, kconfig, kconfigwidgets, kcoreaddons, kcrash, kdbusaddons, kguiaddons, ki18n, kiconthemes, kitemviews, kjobwidgets, kservice, kwallet, kwidgetsaddons, kwindowsystem, libxml2, libxslt, qt6]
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
