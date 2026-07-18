---
name: unifdef
version: 2.12
src: https://dotat.at/prog/unifdef/unifdef-{version}.tar.xz
---
# Get Package

# Build

make 

# Install
mkdir -p $PKG_DIR/usr/bin
mkdir -p $PKG_DIR/usr/share/man/man1
install -m 0755 unifdef $PKG_DIR/usr/bin/
install -m 0755 unifdefall.sh $PKG_DIR/usr/bin/unifdefall
install -m 0644 unifdefall.sh $PKG_DIR/usr/share/man/man1/
