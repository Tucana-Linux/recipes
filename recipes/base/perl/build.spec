---
name: perl
version: 5.42.2
src: https://www.cpan.org/src/5.0/perl-{version}.tar.xz
depends: [gdbm, glibc, libxcrypt]
make_depends: [bash, binutils, coreutils, gawk, gcc, gdbm, glibc, grep, groff, make, sed, zlib]
---
# Get Package

# Build

export BUILD_ZLIB=False
export BUILD_BZIP2=0

sh Configure -des                                         \
             -Dprefix=/usr                                \
             -Dvendorprefix=/usr                          \
             -Dprivlib=/usr/lib/perl5/$MAJOR/core_perl      \
             -Darchlib=/usr/lib/perl5/$MAJOR/core_perl      \
             -Dsitelib=/usr/lib/perl5/$MAJOR/site_perl      \
             -Dsitearch=/usr/lib/perl5/$MAJOR/site_perl     \
             -Dvendorlib=/usr/lib/perl5/$MAJOR/vendor_perl  \
             -Dvendorarch=/usr/lib/perl5/$MAJOR/vendor_perl \
             -Dman1dir=/usr/share/man/man1                \
             -Dman3dir=/usr/share/man/man3                \
             -Dpager="/usr/bin/less -isR"                 \
             -Duseshrplib                                 \
             -Dusethreads

make 

# Install
sudo make DESTDIR=$PKG_DIR install
sudo make install

unset BUILD_ZLIB BUILD_BZIP2
