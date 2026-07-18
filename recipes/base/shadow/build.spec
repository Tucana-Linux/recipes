---
name: shadow
version: 4.19.4
src: https://github.com/shadow-maint/shadow/releases/download/{version}/shadow-{version}.tar.xz
depends: [glibc, pam]
make_depends: [acl, attr, bash, binutils, coreutils, diffutils, findutils, gawk, gcc, gettext, glibc, grep, libcap, make, sed, pam]
---
# Get Package

# Build

sed -i 's/groups$(EXEEXT) //' src/Makefile.in          &&

find man -name Makefile.in -exec sed -i 's/groups\.1 / /'   {} \; &&
find man -name Makefile.in -exec sed -i 's/getspnam\.3 / /' {} \; &&
find man -name Makefile.in -exec sed -i 's/passwd\.5 / /'   {} \; &&

sed -e 's@#ENCRYPT_METHOD DES@ENCRYPT_METHOD YESCRYPT@' \
    -e 's@/var/spool/mail@/var/mail@'                   \
    -e '/PATH=/{s@/sbin:@@;s@/bin:@@}'                  \
    -i etc/login.defs          

./configure --sysconfdir=/etc               \
            --disable-static                \
            --without-libbsd                 \
            --with-{b,yes}crypt              \
            --with-group-name-max-length=32 &&

make 

# Install
mkdir -p $PKG_DIR
make DESTDIR=$PKG_DIR exec_prefix=/usr  install
make DESTDIR=$PKG_DIR -C  man install-man
mkdir -p /etc/default

mkdir -p /pkgs/shadow/etc/default

install -v -Dm644 /pkgs/shadow/etc/login.defs /pkgs/shadow/etc/login.defs.orig &&
for FUNCTION in FAIL_DELAY               \
                FAILLOG_ENAB             \
                LASTLOG_ENAB             \
                MAIL_CHECK_ENAB          \
                OBSCURE_CHECKS_ENAB      \
                PORTTIME_CHECKS_ENAB     \
                QUOTAS_ENAB              \
                CONSOLE MOTD_FILE        \
                FTMP_FILE NOLOGINS_FILE  \
                ENV_HZ PASS_MIN_LEN      \
                SU_WHEEL_ONLY            \
                CRACKLIB_DICTPATH        \
                PASS_CHANGE_TRIES        \
                PASS_ALWAYS_WARN         \
                CHFN_AUTH ENCRYPT_METHOD \
                ENVIRON_FILE
do
    sed -i "s/^${FUNCTION}/# &/" /pkgs/shadow/etc/login.defs
done
mkdir -p /pkgs/shadow/etc/pam.d
cp ../login /pkgs/shadow/etc/pam.d/login

cp ../passwd /pkgs/shadow/etc/pam.d/passwd

cp ../su /pkgs/shadow/etc/pam.d/su

cp ../chpasswd /pkgs/shadow/etc/pam.d/chpasswd

sed -e 's/chpasswd/newusers/' /pkgs/shadow/etc/pam.d/chpasswd >/pkgs/shadow/etc/pam.d/newusers

cp ../chage /pkgs/shadow/etc/pam.d/chage

for PROGRAM in chfn chgpasswd chsh groupadd groupdel \
               groupmems groupmod useradd userdel usermod
do
    install -v -m644 /pkgs/shadow/etc/pam.d/chage /pkgs/shadow/etc/pam.d/${PROGRAM}
    sed -i "s/chage/$PROGRAM/"  /pkgs/shadow/etc/pam.d/${PROGRAM}
done
[ -f /pkgs/shadow/etc/login.access ] && mv -v /pkgs/shadow/etc/login.access{,.NOUSE}
[ -f /pkgs/shadow/etc/limits ] && mv -v /pkgs/shadow/etc/limits{,.NOUSE}

sudo 

#cp -rpv shadow/* /
