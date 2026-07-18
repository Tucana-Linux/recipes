---
name: file
version: 5.46
src: https://astron.com/pub/file/file-{version}.tar.gz
depends: [glibc, bzip2, xz, zlib]
---
<<<<<<< HEAD
=======
>>>>>>> parent of c05c8e4de (Update file to 5.47)

# Get Package

# Build

./configure --prefix=/usr

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install
