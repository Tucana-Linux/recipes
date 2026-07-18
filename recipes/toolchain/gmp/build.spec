---
name: gmp
version: 6.3.0
src: https://gnu.mirror.constant.com/gmp/gmp-{version}.tar.xz
depends: [bash]
---
# Get Package

# Build
# gcc 15 fix
sed -i '/long long t1;/,+1s/()/(...)/' configure
cp -v configfsf.guess config.guess
cp -v configfsf.sub   config.sub

./configure --prefix=/usr    \
            --enable-cxx     \
            --disable-static \

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
