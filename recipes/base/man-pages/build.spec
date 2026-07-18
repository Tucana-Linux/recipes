---
name: man-pages
version: 6.17
src: https://www.kernel.org/pub/linux/docs/man-pages/man-pages-{version}.tar.xz
depends: [libpipeline]
make_depends: [make, sed, gcc, coreutils]
---
# Get Package

# Build

rm -v man3/crypt*
# Install
sudo make -R GIT=false prefix=/usr DESTDIR=$PKG_DIR install
