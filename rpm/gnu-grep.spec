%bcond_with doc

Summary: The GNU versions of grep pattern matching utilities
%define _name grep
Name: gnu-%{_name}
Version: 3.12
Release: 0
License: GPLv3+
Source: %{name}-%{version}.tar.bz2
Source1: posync.sh
Source2: af.po
Source3: ar.po
Source4: be.po
Source5: bg.po
Source6: ca.po
Source7: cs.po
Source8: da.po
Source9: de.po
Source10: el.po
Source11: eo.po
Source12: es.po
Source13: et.po
Source14: eu.po
Source15: fi.po
Source16: fr.po
Source17: ga.po
Source18: gl.po
Source19: he.po
Source20: hr.po
Source21: hu.po
Source22: id.po
Source23: it.po
Source24: ja.po
Source25: ka.po
Source26: kab.po
Source27: kk.po
Source28: ko.po
Source29: ky.po
Source30: lt.po
Source31: lv.po
Source32: nb.po
Source33: nl.po
Source34: pa.po
Source35: pl.po
Source36: pt.po
Source37: pt_BR.po
Source38: ro.po
Source39: ru.po
Source40: sk.po
Source41: sl.po
Source42: sr.po
Source43: sv.po
Source44: ta.po
Source45: th.po
Source46: tr.po
Source47: uk.po
Source48: vi.po
Source49: zh_CN.po
Source50: zh_TW.po
Source51: polist.inc
Patch0: grep-3.12-tests-drop.patch
Patch1: grep-3.12-gnulib-tests-drop.patch
Patch2: grep-3.12-fix-bootstrap.patch
Patch3: grep-3.12-backport-build-port-to-pkg.m4-serial-12.patch
URL: http://www.gnu.org/software/grep/
BuildRequires: gettext
BuildRequires: pkgconfig(libpcre2-8)
BuildRequires: gperf
%{?with_doc:BuildRequires texinfo texinfo-tex}
Obsoletes: %{_name} < 1:2.5.1a+git1
Provides: %{_name} = 1:2.5.1a+git1

%description
The GNU versions of commonly used grep utilities.  Grep searches
through textual input for lines which contain a match to a specified
pattern and then prints the matching lines.  GNU's grep utilities
include grep, egrep and fgrep.

You should install grep on your system, because it is a very useful
utility for searching through text.

%if 0%{?with_doc}
%package doc
Summary:   Documentation for %{name}
Requires:  %{name} = %{version}-%{release}
Obsoletes: %{_name}-docs < 1:2.5.1a+git1
Provides: %{_name}-docs = 1:2.5.1a+git1

%description doc
Man and info pages for %{name}.
%endif

%package locale
Summary: Translations and Locale for package %{name}

%description locale
This package provides translations for package %{name}.

%prep
%autosetup -p1 -n %{name}-%{version}/upstream

# bootstrap po files ourself
for source in %{sources} ; do
    case $source in
        *.po) cp $source po/. ;;
        *) : ;;
    esac
done
ls po/*.po |sed 's|.*/||; s|\.po$||' > po/LINGUAS

%{?!with_doc:sed '/makeinfo/d' -i bootstrap.conf}


%build

# Set tarball-version so the gnu version script picks it up
# to set the application version
echo %{version} > .tarball-version

./bootstrap --no-git \
            --gnulib-srcdir=gnulib \
            --skip-po

%configure \
           CFLAGS="-I%{_includedir}/pcre" \
           CFLAGS="$RPM_OPT_FLAGS"

%make_build po lib src tests gnulib-tests %{?with_doc: doc}

%install
for dir in po lib src %{?with_doc: doc}; do
    %{__make} -C $dir install DESTDIR=%{?buildroot} INSTALL="%{__install} -p"
done

%find_lang %{_name}

%check
for dir in tests gnulib-tests ; do
    %{__make} -C $dir check
done

%files locale -f %{_name}.lang

%files
%license COPYING
%{_bindir}/*

%if 0%{?with_doc}
%files doc
%{_infodir}/%{_name}.*
%{_mandir}/man1/*%{_name}.*
%endif
