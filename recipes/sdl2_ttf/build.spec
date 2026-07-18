---
name: sdl2_ttf
version: 3.2.2
src: https://github.com/libsdl-org/SDL_ttf/releases/download/release-{version}/SDL2_ttf-{version}.tar.gz
depends: [sdl2, freetype2]
---
# Get Package

# Build

autoreconf -fiv

./configure --prefix=/usr --disable-static --disable-freetype-builtin --disable-harfbuzz-builtin

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
