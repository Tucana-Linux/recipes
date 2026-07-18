---
name: grub
version: 2.14
src: https://gnu.mirror.constant.com/grub/grub-{version}.tar.xz
depends: [glibc]
make_depends: [base, efibootmgr, freetype2]
extra_src:
  - https://unifoundry.com/pub/unifont/unifont-15.0.06/font-builds/unifont-15.0.06.pcf.gz
---
# Get Package

# Build EFI

mkdir -pv /pkgs/grub/usr/share/fonts/unifont &&
gunzip -c ../unifont-15.0.06.pcf.gz > $PKG_DIR/usr/share/fonts/unifont/unifont.pcf
# Fix missing file
echo depends bli part_gpt > grub-core/extra_deps.lst

./configure --prefix=/usr        \
            --sysconfdir=/etc    \
            --disable-efiemu     \
            --enable-grub-mkfont \
            --with-platform=efi  \
            --target=x86_64      \
            --disable-werror 

make 
sudo make DESTDIR=$PKG_DIR install

# Remove EFI Files

# Build BIOS 

mkdir -pv /pkgs/grub/usr/share/fonts/unifont &&
echo depends bli part_gpt > grub-core/extra_deps.lst
gunzip -c ../unifont-15.0.06.pcf.gz > $PKG_DIR/usr/share/fonts/unifont/unifont.pcf

./configure --prefix=/usr        \
            --sysconfdir=/etc    \
            --disable-efiemu     \
            --disable-werror 
sudo make DESTDIR=$PKG_DIR install
mkdir -p $PKG_DIR/etc/default
cp ../grub $PKG_DIR/etc/default/grub

mkdir -p $PKG_DIR/boot/grub

# Package into 1 cohesive package
