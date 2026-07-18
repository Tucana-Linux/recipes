---
name: sendmail
version: 8.18.1
src: https://ftp.sendmail.org/sendmail.{version}.tar.gz
depends: [openldap-client, cyrus-sasl]
make_depends: [ghostscript]
extra_src:
  - https://www.linuxfromscratch.org/blfs/downloads/systemd/blfs-systemd-units-$BLFS_SYSTEMD_VER.tar.xz
---
# Get Package

# Build
export MAXDAEMONS=64
export HAS_GETHOSTBYNAME2=1
export HASFLOCK=1

mkdir -p $PKG_DIR/usr/bin
mkdir -p $PKG_DIR/usr/sbin
mkdir -p $PKG_DIR/usr/share/doc
mkdir -p $PKG_DIR/etc
mkdir -p /pkgs/sendmail/usr/share/man/man8
mkdir -p /pkgs/sendmail/usr/share/man/man5
mkdir -p /pkgs/sendmail/usr/share/man/man1

cat >> devtools/Site/site.config.m4 << "EOF"
APPENDDEF(`confENVDEF',`-DSTARTTLS -DSASL -DLDAPMAP -DHASFLOCK')
APPENDDEF(`confLIBS', `-lssl -lcrypto -lsasl2 -lldap -llber -ldb')
APPENDDEF(`confINCDIRS', `-I/usr/include/sasl')
EOF
cat >> devtools/Site/site.config.m4 << "EOF"
define(`confMANGRP',`root')
define(`confMANOWN',`root')
define(`confSBINGRP',`root')
define(`confUBINGRP',`root')
define(`confUBINOWN',`root')
EOF

sed -i 's|/usr/man/man|/usr/share/man/man|' \
    devtools/OS/Linux           

cd sendmail                     
sh Build                        
cd ../cf/cf                     
cp generic-linux.mc sendmail.mc 
DESTDIR=$PKG_DIR sh Build sendmail.cf
install -v -d -m755 $PKG_DIR/etc/mail 
DESTDIR=$PKG_DIR sh Build install-cf 

cd ../..            
DESTDIR=$PKG_DIR sh Build install    

install -v -m644 cf/cf/{submit,sendmail}.mc $PKG_DIR/etc/mail 
cp -v -R cf/* $PKG_DIR/etc/mail                               

install -v -m755 -d $PKG_DIR/usr/share/doc/sendmail-$PKG_VER/{cf,sendmail} 

install -v -m644 CACerts FAQ KNOWNBUGS LICENSE PGPKEYS README RELEASE_NOTES \
        $PKG_DIR/usr/share/doc/sendmail-$PKG_VER 

install -v -m644 sendmail/{README,SECURITY,TRACEFLAGS,TUNING} \
        $PKG_DIR/usr/share/doc/sendmail-$PKG_VER/sendmail 

install -v -m644 cf/README $PKG_DIR/usr/share/doc/sendmail-$PKG_VER/cf 

for manpage in sendmail editmap mailstats makemap praliases smrsh
do
    install -v -m644 $manpage/$manpage.8 $PKG_DIR/usr/share/man/man8
done 
make DESTDIR=$PKG_DIR install

cd doc/op                                       
sed -i 's/groff/GROFF_NO_SGR=1 groff/' Makefile 
make op.txt op.pdf
install -v -d -m755 $PKG_DIR/usr/share/doc/sendmail-$PKG_VER 
install -v -m644 op.ps op.txt op.pdf $PKG_DIR/usr/share/doc/sendmail-$PKG_VER 
cd ../..

# Install
# Systemd units
tar -xvf blfs-systemd-units-$BLFS_SYSTEMD_VER.tar.xz
cd blfs-systemd-units-$BLFS_SYSTEMD_VER
make DESTDIR=$PKG_DIR install-sendmail

sudo
