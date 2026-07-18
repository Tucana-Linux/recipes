---
name: ruby
version: 4.0.2
src: https://cache.ruby-lang.org/pub/ruby/4.0/ruby-{version}.tar.xz
depends: [libyaml, graphviz]
make_depends: [rustc]
---
# Get Package

# Build

./configure --prefix=/usr      \
            --enable-shared    \
            --without-valgrind \
            --without-baseruby \
            --docdir=/usr/share/doc/ruby

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
