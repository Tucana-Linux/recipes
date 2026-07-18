---
name: ttf-nerd-fonts-symbols
version: 3.3.0
src: https://github.com/ryanoasis/nerd-fonts/releases/download/v{version}/NerdFontsSymbolsOnly.zip
make_depends: [unzip]
---
# no currency

# Get Package

mkdir -p $DIR
unzip ../$TAR
# Install
mkdir -p $PKG_DIR/usr/share/fontconfig/conf.avail/
mkdir -p $PKG_DIR/usr/share/licenses/$PACKAGE
mkdir -p $PKG_DIR/usr/share/fonts/

install LICENSE $PKG_DIR/usr/share/licenses/
install *.ttf $PKG_DIR/usr/share/fonts/
install *.conf $PKG_DIR/usr/share/fontconfig/conf.avail/
