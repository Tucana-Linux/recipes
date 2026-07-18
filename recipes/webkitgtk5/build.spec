---
name: webkitgtk5.0
version: 2.52.1
src: https://webkitgtk.org/releases/webkitgtk-{version}.tar.xz
depends: [libavif, cairo, flite, libjxl, gst-plugins-base, woff2, gst-plugins-bad, gtk3, libsoup3, icu, lcms, libgudev, libsecret, libsoup, libwebp, mesa, openjpeg, ruby, sqlite, which, wpebackend-foo, enchant, geoclue, gobject-introspection, hicolor-icons, libnotify, wayland, xdg-dbus-proxy]
make_depends: [flite, bubblewrap, unifdef, gi-docgen, libavif, sysprof]
---
# Get Package

# Build
mkdir build1 &&
cd    build1 &&

cmake -DPORT=GTK \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_INSTALL_LIBDIR=lib \
    -DCMAKE_INSTALL_LIBEXECDIR=lib \
    -DCMAKE_SKIP_RPATH=ON \
    -DUSE_GTK4=ON \
    -DUSE_LIBBACKTRACE=OFF \
    -DUSE_LIBHYPHEN=OFF \
    -DENABLE_GAMEPAD=OFF \
    -DUSE_SOUP2=OFF \
    -DENABLE_DOCUMENTATION=ON \
    -DENABLE_MINIBROWSER=ON \
    -G Ninja \
    ..

ninja -j6

# Install
ninja install
DESTDIR=$PKG_DIR ninja install

#Strip binaries
pushd .
cd $PKG_DIR/usr/lib
strip $(file * | grep ELF | sed 's/:.*//')
popd
