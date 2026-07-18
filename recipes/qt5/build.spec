---
name: qt5
version: 5.15.17
src: https://download.qt.io/archive/qt/5.15/{version}/single/qt-everywhere-opensource-src-{version}.tar.xz
patches:
  - qt-$PKG_VER-kde.patch
  - qt-gcc14.patch
---
#ARCH_PKG=qt5-base
#ARCH_VAR=_basever
# Get Package

# Build

mkdir -pv qtbase/.git
sed -e "/pragma once/a#include <cstdint>"                                      \
    -i qtlocation/src/3rdparty/mapbox-gl-native/include/mbgl/util/geometry.hpp \
       qtlocation/src/3rdparty/mapbox-gl-native/include/mbgl/util/string.hpp   \
       qtlocation/src/3rdparty/mapbox-gl-native/src/mbgl/gl/stencil_mode.hpp
sed -e "/c++1z/s;^CONFIG;#CONFIG;" \
    -e "s;c++14;c++17;"            \
    -i qtlocation/src/3rdparty/mapbox-gl-native/mapbox-gl-native.pro
./configure -prefix /usr                              \
            -sysconfdir /etc/xdg                      \
            -confirm-license                          \
            -opensource                               \
            -dbus-linked                              \
            -openssl-linked                           \
            -system-harfbuzz                          \
            -system-sqlite                            \
            -nomake examples                          \
            -no-rpath                                 \
            -journald                                 \
            -skip qtwebengine                         \
            -archdatadir    /usr/lib/qt5                \
            -bindir         /usr/bin                    \
            -plugindir      /usr/lib/qt5/plugins        \
            -importdir      /usr/lib/qt5/imports        \
            -headerdir      /usr/include/qt5            \
            -datadir        /usr/share/qt5              \
            -docdir         /usr/share/doc/qt5          \
            -translationdir /usr/share/qt5/translations \
            -examplesdir    /usr/share/doc/qt5/examples
make 

# Install

make INSTALL_ROOT=$PKG_DIR install

# Remove the references to the build directory in the perl files
find $PKG_DIR/usr/ -name \*.prl \
   -exec sed -i -e '/^QMAKE_PRL_BUILD_DIR/d' {} \;

# Create the .desktop files

install -v -dm755 $PKG_DIR/usr/share/pixmaps/                  &&

install -v -Dm644 qttools/src/assistant/assistant/images/assistant-128.png \
                  $PKG_DIR/usr/share/pixmaps/assistant-qt5.png &&

install -v -Dm644 qttools/src/designer/src/designer/images/designer.png \
                  $PKG_DIR/usr/share/pixmaps/designer-qt5.png  &&

install -v -Dm644 qttools/src/linguist/linguist/images/icons/linguist-128-32.png \
                  $PKG_DIR/usr/share/pixmaps/linguist-qt5.png  &&

install -v -Dm644 qttools/src/qdbus/qdbusviewer/images/qdbusviewer-128.png \
                  $PKG_DIR/usr/share/pixmaps/qdbusviewer-qt5.png &&

install -dm755 $PKG_DIR/usr/share/applications &&

cp ../assistant-qt5.desktop $PKG_DIR/usr/share/applications/assistant-qt5.desktop

cp ../designer-qt5.desktop $PKG_DIR/usr/share/applications/designer-qt5.desktop

cp ../linguist-qt5.desktop $PKG_DIR/usr/share/applications/linguist-qt5.desktop

cp ../qdbusviewer-qt5.desktop $PKG_DIR/usr/share/applications/qdbusviewer-qt5.desktop

# End Creation of .desktop files

# Add the -qt5 executables

for file in moc uic rcc qmake lconvert lrelease lupdate; do
  ln -sfrvn /usr/bin/$file $PKG_DIR/usr/bin/$file-qt5
done
   
   

# Method 2 Install
cp -rpv $PACKAGE/* /
