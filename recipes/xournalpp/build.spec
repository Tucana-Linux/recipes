---
name: xournalpp
version: 1.2.8
src: https://github.com/xournalpp/xournalpp/archive/refs/tags/v{version}.tar.gz
depends: [gtksourceview4, libzip, gtk3, poppler, libxml2, libsndfile, portaudio, lua]
make_depends: [libzip, gtksourceview4, gtk3, poppler, libxml2, libsndfile, portaudio, cmake, doxygen, graphviz]
---
# Get Package

# Build

mkdir build
cd build

cmake -DCMAKE_INSTALL_PREFIX=/usr -G Ninja ..

ninja

# Install
sudo  DESTDIR=$PKG_DIR ninja install
sudo ninja install
