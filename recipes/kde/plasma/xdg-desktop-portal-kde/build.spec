---
name: xdg-desktop-portal-kde
version: 6.4.0
src: https://download.kde.org/stable/plasma/{version}/xdg-desktop-portal-kde-{version}.tar.xz
depends: [glibc, kconfig, kcoreaddons, kglobalaccel, kiconthemes, ki18n, kio, kirigami, kitemviews, knotifications, kpipewire, kservice, kstatusnotifieritem, kwayland, kwindowsystem, libxkbcommon, plasma-workspace, qt6, wayland, xdg-desktop-portal]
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
