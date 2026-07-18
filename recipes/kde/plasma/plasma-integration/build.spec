---
name: plasma-integration
version: 6.4.0
src: https://download.kde.org/stable/plasma/{version}/plasma-integration-{version}.tar.xz
depends: [glibc, kcolorscheme, kcompletion, kconfig, kcoreaddons, kguiaddons, kiconthemes, ki18n, kio, kjobwidgets, kservice, kstatusnotifieritem, kwidgetsaddons, kwindowsystem, kxmlgui, libxcb, libXcursor, qqc2-breeze-style, qqc2-desktop-style, qt6, wayland, kcompletion5, kconfig5, kconfigwidgets5, kcoreaddons5, ki18n5, kiconthemes5, kio5, kjobwidgets5, knotifications5, kservice5, kwayland5, kwidgetsaddons5, kwindowsystem5, kxmlgui5]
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
