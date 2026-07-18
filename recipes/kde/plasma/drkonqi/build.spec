---
name: drkonqi
version: 6.4.0
src: https://download.kde.org/stable/plasma/{version}/drkonqi-{version}.tar.xz
depends: [xxhash, libgcc, gdb, glibc, kcmutils, kconfig, kcoreaddons, kcrash, ki18n, kidletime, kio, kirigami, kitemmodels, knotifications, kservice, kstatusnotifieritem, kwallet, kwidgetsaddons, kwindowsystem, polkit-qt, python, python-psutil, syntax-highlighting]
make_depends: [ecm]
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
