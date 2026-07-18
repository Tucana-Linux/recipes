---
name: intel-media-sdk
version: 22.5.4
src: https://github.com/Intel-Media-SDK/MediaSDK/archive/refs/tags/intel-mediasdk-{version}.tar.gz
depends: [libgcc, glibc, intel-media-driver, libdrm, libva, wayland]
make_depends: [cmake, intel-media-driver, libdrm, libpciaccess, libva, libX11, libxcb, python, wayland]
patches:
  - 020-intel-media-sdk-libcttmetrics-static-only.patch
  - 030-intel-media-sdk-gcc13-fix.patch
  - 040-intel-media-sdk-gcc15-fix.patch
---
# No longer getting updates

#HOLD_TUCANA

# Heavily based on https://gitlab.archlinux.org/archlinux/packaging/packages/intel-media-sdk/-/blob/main/PKGBUILD?ref_type=heads

# Get Package

# Build

mkdir -p build
cd build

cmake \
    -DBUILD_ALL:BOOL='ON' \
    -DBUILD_TOOLS:BOOL='ON' \
    -DCMAKE_BUILD_TYPE:STRING='None' \
    -DCMAKE_INSTALL_PREFIX:PATH='/usr' \
    -DCMAKE_POLICY_VERSION_MINIMUM:STRING='3.5.0' \
    -DENABLE_ITT:BOOL='OFF' \
    -DENABLE_OPENCL:BOOL='OFF' \
    -DENABLE_WAYLAND:BOOL='ON' \
    -DENABLE_X11_DRI3:BOOL='ON' \
    -DMFX_APPS_DIR='/usr/lib/mfx' \
    -Wno-dev \
    ..

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
