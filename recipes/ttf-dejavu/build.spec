---
name: ttf-dejavu
version: 2.37
src: https://sourceforge.net/projects/dejavu/files/dejavu/{version}/dejavu-fonts-{version}.tar.bz2
make_depends: [fontforge, git, perl-font-ttf]
---
# heavily inspired on arch's build script

# Get Package

# Build

make full-ttf 

# Install
install -Dm0644 -t $PKG_DIR/usr/share/fonts/TTF build/*.ttf
install -Dm0644 -t $PKG_DIR/usr/share/fonts/conf.avail fontconfig/*.conf
mkdir -p $PKG_DIR/usr/share/fontconfig/conf.avail
ln -srt $PKG_DIR/usr/share/fontconfig/conf.default $PKG_DIR/usr/share/fontconfig/conf.avail/*
