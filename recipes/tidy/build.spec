---
name: tidy
version: 5.8.0
src: https://github.com/htacg/tidy-html5/archive/{version}/tidy-html5-{version}.tar.gz
depends: [libxslt]
---
# Get Package

# Build

cd build/cmake &&

cmake -DCMAKE_INSTALL_PREFIX=/usr \
      -DCMAKE_BUILD_TYPE=Release  \
      -DBUILD_TAB2SPACE=ON        \
      ../.. 

make 

# Install
mkdir -p $PKG_DIR/usr/bin
install -v -m755 tab2space /usr/bin
install -v -m755 tab2space $PKG_DIR/usr/bin
sudo make DESTDIR=$PKG_DIR install
sudo make install
