---
name: libcupsfilters
version: 2.1.1
src: https://github.com/OpenPrinting/libcupsfilters/releases/download/{version}/libcupsfilters-{version}.tar.xz
depends: [mupdf, libjpeg-turbo, libpng, libexif, libtiff, glib, ghostscript, lcms, poppler, qpdf]
make_depends: [cups]
---
# Get Package
# Build
./configure --prefix=/usr                   \
            --disable-static                \

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
