---
name: linux-tucana
version: 6.19.12
src: https://cdn.kernel.org/pub/linux/kernel/v6.x/linux-{version}.tar.xz
make_depends: [bc, check, gcc, make, bison, openssl, gawk, autoconf]
---
KERNEL_VERSION=$(echo $DIR | sed 's/linux-//')

# Always use /usr/src
cd /usr/src

# Build
# Copy .config
cp /boot/config-tucana .config
# Add extraversions so that modules directory doesn't confllict with self-builds
sed -i 's/EXTRAVERSION\ =/EXTRAVERSION\ =\ -tucana/' Makefile
make olddefconfig
make 

# Install into the proper location

mkdir -p ../$PACKAGE/boot
mkdir -p ../$PACKAGE/usr

make INSTALL_MOD_PATH=../$PACKAGE/usr modules_install

if [[ $(
if [[ $(
else
    
fi

mkdir -p ../$PACKAGE-headers/usr/src
cd ..

# Package

# Setup backup file
cd /usr/src
cd $PACKAGE 
find . -type f | cut -c2- > backup
sed -i '/config-tucana/d'   backup
cd ..

# Move to /pkgs
cd /usr/src
mv $PACKAGE /pkgs
mv $PACKAGE-headers /pkgs
echo "" > $PKG_DIR/depends
echo "bc check gcc make bison openssl gawk autoconf" > $PKG_DIR/make-depends

# Install
echo "$PACKAGE rsync" > $PKG_DIR-headers/depends
tar -cvapf $PACKAGE.tar.xz $PACKAGE
tar -cvapf $PACKAGE-headers.tar.xz $PACKAGE-headers
cp $PACKAGE.tar.xz /finished
cp $PACKAGE-headers.tar.xz /finished
