---
name: moonlight
version: 6.1.0
src: https://github.com/moonlight-stream/moonlight-qt/releases/download/v{version}/MoonlightSrc-{version}.tar.gz
depends: [ffmpeg, qt6, sdl2_ttf]
---
# Get Package

mkdir -p $DIR
tar -xvf ../$TAR

# Build
qmake6 PREFIX="$PKG_DIR/usr" moonlight-qt.pro
make release 

# Install
sudo  make DESTDIR=$PKG_DIR install
sudo make install
