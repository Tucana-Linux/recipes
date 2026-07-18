---
name: jq
version: 1.8.1
src: https://github.com/stedolan/jq/releases/download/jq-{version}/jq-{version}.tar.gz
depends: [onig]
make_depends: [jsoncpp]
---
#NLFS

# Get Package

# Build
export CFLAGS+=" -fPIE"
autoreconf -fiv 
./configure --prefix=/usr --disable-mantainer-mode

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
