---
name: nspr
version: 4.38.2
src: https://archive.mozilla.org/pub/nspr/releases/v{version}/src/nspr-{version}.tar.gz
depends: [glibc]
---
# Get Package

# Build

cd nspr                                                     &&
sed -ri '/^RELEASE/s/^/#/' pr/src/misc/Makefile.in &&
sed -i 's#$(LIBRARY) ##'   config/rules.mk         &&

./configure --prefix=/usr \
            --with-mozilla \
            --with-pthreads \
            $([ $(uname -m) = x86_64 ] && echo --enable-64bit) &&

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
