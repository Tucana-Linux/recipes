---
name: mupdf
version: 1.27.1
src: https://www.mupdf.com/downloads/archive/mupdf-{version}-source.tar.gz
depends: [lcms, glu, xorg-libs, harfbuzz, libjpeg-turbo, openjpeg, curl]
---
# Get Package

# Build

cat > user.make << EOF &&
USE_SYSTEM_FREETYPE := yes
USE_SYSTEM_HARFBUZZ := yes
USE_SYSTEM_JBIG2DEC := no
USE_SYSTEM_JPEGXR := no # not used without HAVE_JPEGXR
USE_SYSTEM_LCMS2 := no # need lcms2-art fork
USE_SYSTEM_LIBJPEG := yes
USE_SYSTEM_MUJS := no # build needs source anyway
USE_SYSTEM_OPENJPEG := yes
USE_SYSTEM_ZLIB := yes
USE_SYSTEM_GLUT := no # need freeglut2-art fork
USE_SYSTEM_CURL := yes
USE_SYSTEM_GUMBO := no
EOF
export XCFLAGS=-fPIC                               &&
make build=release shared=yes                       &&
unset XCFLAGS

# Install

make prefix=$PKG_DIR/usr                        \
     shared=yes                         \
     install                            &&

chmod 755 $PKG_DIR/usr/lib/libmupdf.so          &&
ln -sfv mupdf-x11 $PKG_DIR/usr/bin/mupdf

cp -rpv $PKG_DIR/* /
