---
name: gst-plugins-rs
version: 1.26.10
src: https://gitlab.freedesktop.org/gstreamer/gst-plugins-rs/-/archive/gstreamer-{version}/gst-plugins-rs-gstreamer-{version}.tar.gz
depends: [dav1d, gst-plugins-base, gst-plugins-bad, gtk4, openssl]
make_depends: [rustc, cargo-c, dav1d, gst-plugins-bad, gst-plugins-base, gtk4, meson, nasm, openssl, libsodium]
---
# Get Package

# Build
export SODIUM_USE_PKG_CONFIG=1
cargo fetch --target="x86_64-unknown-linux-gnu" --locked
mkdir build
cd build

meson setup --prefix=/usr --buildtype=release  ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
