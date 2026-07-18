---
name: duktape
version: 2.7.0
src: https://duktape.org/duktape-{version}.tar.xz
depends: [glibc]
---
# Get Package

# Build
sed -i 's/-Os/-O2/' Makefile.sharedlibrary

make -f Makefile.sharedlibrary INSTALL_PREFIX=/usr 

# Install
make -f Makefile.sharedlibrary INSTALL_PREFIX=/usr install
make DESTDIR=$PKG_DIR -f Makefile.sharedlibrary INSTALL_PREFIX=/usr install
