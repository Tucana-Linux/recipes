---
name: ghostscript
version: gs10070
src: https://github.com/ArtifexSoftware/ghostpdl-downloads/releases/download/{version}/ghostscript-$(echo {version} | sed 's/gs\([0-9]\{2\}\)\([0-9]\{2\}\)\([0-9]\)/\1.\2.\3/').tar.xz
depends: [libpaper, fontconfig, freetype2, lcms, libjpeg-turbo, libpng, libtiff, openjpeg, cairo, gtk3, libidn2]
make_depends: [cups]
---
PKG_VER_SEMANTIC=$(echo $PKG_VER | sed 's/gs\([0-9]\{2\}\)\([0-9]\{2\}\)\([0-9]\)/\1.\2.\3/')

# Get Package

# Build
rm -rf freetype lcms2mt jpeg libpng openjpeg zlib
CFLAGS="$CFLAGS -fPIC" ./configure --prefix=/usr           \
            --disable-compile-inits \
            --with-system-libtiff \
        
CFLAGS="$CFLAGS -fPIC" make 

make so 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make DESTDIR=$PKG_DIR soinstall
mkdir -p $PKG_DIR/usr/share/include/ghostscript
install -v -m644 base/*.h $PKG_DIR/usr/include/ghostscript &&
ln -sfvn ghostscript $PKG_DIR/usr/include/ps

mv -v $PKG_DIR/usr/share/doc/ghostscript/$PKG_VER_SEMANTIC $PKG_DIR/usr/share/doc/ghostscript-$PKG_VER_SEMANTIC &&
rm -r /usr/share/doc/ghostscript &&
cp -r examples/ -T $PKG_DIR/usr/share/ghostscript/$PKG_VER_SEMANTIC/examples
