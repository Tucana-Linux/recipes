---
name: libbytesize
version: 2.12
src: https://github.com/storaged-project/libbytesize/releases/download/{version}/libbytesize-{version}.tar.gz
depends: [pcre, pygments]
---
# Get Package

# Build

./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
