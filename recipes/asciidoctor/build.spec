---
name: asciidoctor
version: 2.0.26
src: https://github.com/asciidoctor/asciidoctor/archive/v{version}/asciidoctor-{version}.tar.gz
depends: [ruby, asciidoc]
make_depends: [ruby]
---
# Get Package

# Build

gem build asciidoctor.gemspec

# Install
mkdir -p $PKG_DIR/usr/bin $PKG_DIR/usr/share/man/man1
gem install asciidoctor-$PKG_VER.gem -n $PKG_DIR/usr/bin &&

install -vm644 man/asciidoctor.1 $PKG_DIR/usr/share/man/man1
