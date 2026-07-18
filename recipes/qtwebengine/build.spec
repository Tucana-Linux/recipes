---
name: qtwebengine
version: 6.9.1
src: https://download.qt.io/official_releases/qt/6.9/{version}/submodules/qtwebengine-everywhere-src-{version}.tar.xz
depends: [cups, qt6, nss, libxml2, ffmpeg, fontconfig, harfbuzz, pipewire, pulseaudio, icu, libwebp, opus, libevent]
make_depends: [nodejs, python-html5lib, pciutils]
---
# Get Package

# Build

mkdir build
cd build

cmake -DCMAKE_MESSAGE_LOG_LEVEL=STATUS             \
      -DQT_FEATURE_webengine_system_ffmpeg=ON      \
      -DQT_FEATURE_webengine_system_icu=ON         \
      -DQT_FEATURE_webengine_system_libevent=ON    \
      -DQT_FEATURE_webengine_proprietary_codecs=ON \
      -DQT_FEATURE_webengine_webrtc_pipewire=ON    \
      -DQT_BUILD_EXAMPLES_BY_DEFAULT=OFF           \
      -DQT_GENERATE_SBOM=OFF                       \
      -G Ninja ..     

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
