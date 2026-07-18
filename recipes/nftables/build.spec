---
name: nftables
version: 1.1.6
src: https://www.netfilter.org/projects/nftables/files/nftables-{version}.tar.xz
depends: [libedit, libnftnl, ncurses, readline, jansson, gmp, libmnl]
make_depends: [python-build, python-installer, wheel, git, asciidoc]
---
# Get Package

# Build

./configure \
  --prefix=/usr \
  --sysconfdir=/usr/share \
  --with-json \
  --with-cli=readline \
  --disable-python \
  --disable-debug

cd py
python3 -m build --wheel --no-isolation
cd ..

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo python3 -m installer --destdir=$PKG_DIR py/dist/*.whl
mkdir -p $PKG_DIR/etc
cp ../nftables.conf $PKG_DIR/etc/nftables.conf

mkdir -p $PKG_DIR/usr/lib/systemd/system
cp ../nftables.service $PKG_DIR/usr/lib/systemd/system/nftables.service
