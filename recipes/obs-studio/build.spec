---
name: obs-studio
version: 32.0.4
src: https://github.com/obsproject/obs-studio/releases/download/{version}/OBS-Studio-{version}-Sources.tar.gz
depends: [simde, mbedtls, uthash, qt6, ffmpeg, luajit, llvm, xorg]
make_depends: [simde, ecm, mbedtls, nlohmann-json, swig]
extra_src:
  - https://github.com/FFmpeg/nv-codec-headers/releases/download/n12.1.14.0/nv-codec-headers-12.1.14.0.tar.gz
---
export CFLAGS+=" -Wno-error=deprecated-declarations"

# Get Package

# NVENC headers, obs refuses to build without them, if anyone finds an issue with the version being too old file an issue to update, at build time, obs does not like versions > 12.2.x.x

# Build

tar -xf ../nv-codec-headers-12.1.14.0.tar.gz
mkdir build
cd build
cmake -DCMAKE_INSTALL_PREFIX=/usr \
    -DENABLE_BROWSER=OFF \
    -DFFnvcodec_INCLUDE_DIR="../nv-codec-headers-12.1.14.0/include/" \
    -DENABLE_VLC=OFF \
    -DENABLE_NEW_MPEGTS_OUTPUT=OFF \
    -DENABLE_AJA=OFF \
    -DENABLE_WEBSOCKET=OFF \
    -DENABLE_VST=OFF \
    -DENABLE_QSV11=OFF \
    -DENABLE_WEBRTC=OFF \
    -DCALM_DEPRECATION=ON \
    -Wno-dev ..

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
