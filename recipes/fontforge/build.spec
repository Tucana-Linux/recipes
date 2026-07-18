---
name: fontforge
version: 20251009
src: https://github.com/fontforge/fontforge/releases/download/{version}/fontforge-{version}.tar.xz
depends: [gtkmm3, pango, giflib, libtiff, libxml2, libspiro, python, potrace, woff2, gtk3, libuninameslist]
make_depends: [python-sphinx, cmake, git, setuptools]
---
# Get Package

# Build
mkdir build
cd build

cmake -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX=/usr -DENABLE_MAINTAINER_TOOLS=TRUE -DENABLE_FONTFORGE_EXTRAS=TRUE -DUNIX=TRUE -G Ninja ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
