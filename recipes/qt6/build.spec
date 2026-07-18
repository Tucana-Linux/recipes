---
name: qt6
version: 6.9.1
src: https://download.qt.io/archive/qt/6.9/{version}/single/qt-everywhere-src-{version}.tar.xz
depends: [libproxy, libavif, sqlite, xorg, brotli, dbus, fontconfig, libgcc, glibc, glib, harfbuzz, icu, mitkrb, bzip2, mesa, xorg-libs, libjpeg-turbo, libinput, libdrm, libpng, mtdev, pcre, openssl, systemd, libvulkan, vulkan-headers, xorg, zlib, zstd, libtiff]
make_depends: [protobuf-c]
subpackage:
  qt6-doc:
    depends: [qt6]
---
# Get Package

# Build
mkdir build
cd build

cmake -G Ninja \
              -DCMAKE_INSTALL_PREFIX=/usr \
              -DCMAKE_BUILD_TYPE=Release  \
              -DCMAKE_INSTALL_SYSCONFDIR=/etc/xdg \
              -DINSTALL_BINDIR=lib/qt6/bin \
              -DINSTALL_PUBLIC_BINDIR=usr/bin \
              -DINSTALL_LIBEXECDIR=lib/qt6 \
              -DINSTALL_DOCDIR=share/doc/qt6 \
              -DINSTALL_ARCHDATADIR=lib/qt6 \
              -DINSTALL_DATADIR=share/qt6 \
              -DINSTALL_INCLUDEDIR=include/qt6 \
              -DINSTALL_MKSPECSDIR=lib/qt6/mkspecs \
              -DINSTALL_EXAMPLESDIR=share/doc/qt6/examples \
              -DBUILD_qtwebengine=OFF \
              -DBUILD_qtdoc=ON \
              -DBUILD_qttools=ON \
              -DFEATURE_journald=ON \
              -DFEATURE_libproxy=ON \
              -DFEATURE_openssl_linked=ON \
              -DFEATURE_system_sqlite=ON \
              -DQT_FEATURE_vulkan=ON \
              -DFEATURE_system_xcb_xinput=ON \
              -DFEATURE_no_direct_extern_access=ON \
              -DCMAKE_INTERPROCEDURAL_OPTIMIZATION=ON \
              -Wno-dev ..

ninja
ninja docs
# Install

sudo  DESTDIR=$PKG_DIR ninja install
DESTDIR="$QT6_DOC_DIR" ninja install_docs
mkdir -p $PKG_DIR/usr/bin
ln -sfv /usr/lib/qt6/bin/qmake6 $PKG_DIR/usr/bin/
find $PKG_DIR/ -name \*.prl \
   -exec sed -i -e '/^QMAKE_PRL_BUILD_DIR/d' {} \;
cd ..
pushd qttools/src &&

install -v -Dm644 assistant/assistant/images/assistant-128.png       \
                  $PKG_DIR/usr/share/pixmaps/assistant-qt6.png               &&

install -v -Dm644 designer/src/designer/images/designer.png          \
                  $PKG_DIR/usr/share/pixmaps/designer-qt6.png                &&

install -v -Dm644 linguist/linguist/images/icons/linguist-128-32.png \
                  $PKG_DIR/usr/share/pixmaps/linguist-qt6.png                &&

install -v -Dm644 qdbus/qdbusviewer/images/qdbusviewer-128.png       \
                  $PKG_DIR/usr/share/pixmaps/qdbusviewer-qt6.png             &&
popd &&
mkdir -p $PKG_DIR/usr/share/applications

cp ../assistant-qt6.desktop $PKG_DIR/usr/share/applications/assistant-qt6.desktop

cp ../designer-qt6.desktop $PKG_DIR/usr/share/applications/designer-qt6.desktop

cp ../linguist-qt6.desktop $PKG_DIR/usr/share/applications/linguist-qt6.desktop

cp ../qdbusviewer-qt6.desktop $PKG_DIR/usr/share/applications/qdbusviewer-qt6.desktop
