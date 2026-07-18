---
name: webkitgtk
version: 2.52.0
src: https://webkitgtk.org/releases/webkitgtk-{version}.tar.xz
depends: [libjxl, libavif, cairo, woff2, gst-plugins-base, gst-plugins-bad, flite, gtk3, icu, lcms, libgudev, libsecret, libsoup, libwebp, mesa, openjpeg, ruby, sqlite, which, wpebackend-foo, enchant, geoclue, gobject-introspection, hicolor-icons, libnotify, wayland, xdg-dbus-proxy, libavif]
make_depends: [unifdef, gi-docgen, bubblewrap, libavif, sysprof, flite]
---
# Get Package

# Build
mkdir build1 &&
cd    build1 &&

cmake  \
    -DPORT=GTK \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_INSTALL_LIBDIR=lib \
    -DCMAKE_INSTALL_LIBEXECDIR=lib \
    -DCMAKE_SKIP_RPATH=ON \
    -DUSE_GTK4=OFF \
    -DUSE_LIBBACKTRACE=OFF \
    -DUSE_LIBHYPHEN=OFF \
    -DUSE_SOUP2=ON \
    -DENABLE_DOCUMENTATION=ON \
    -DENABLE_GAMEPAD=OFF \
    -DENABLE_MINIBROWSER=ON \
    -Wno-dev -G Ninja ..

ninja -j6

# Install
ninja install
DESTDIR=$PKG_DIR ninja install

#Strip binaries
pushd .
cd $PKG_DIR/usr/lib
strip $(file * | grep ELF | sed 's/:.*//')
popd
