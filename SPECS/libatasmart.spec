Name:           libatasmart
Version:        0.19
Release:        1%{?dist}
Summary:        Library for accessing S.M.A.R.T. features of ATA disks
Summary(ru):    Библиотека для доступа к функциям S.M.A.R.T. в ATA-дисках

License:        LGPL-2.1-or-later
URL:            https://0pointer.de/blog/projects/being-smart.html
Source0:        https://0pointer.de/public/libatasmart-%{version}.tar.xz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  gcc
BuildRequires:  pkgconfig

%description
libatasmart provides an API for accessing S.M.A.R.T. functionality on ATA
devices such as hard drives and SSDs. It allows applications to monitor drive
health and retrieve device status information.

%description -l ru
libatasmart предоставляет API для доступа к функциям S.M.A.R.T. на ATA-устройствах
(жёстких дисках и SSD). Библиотека позволяет мониторить состояние накопителей и
получать информацию об их «здоровье».

%package devel
Summary:        Development files for the libatasmart library
Summary(ru):    Файлы разработки для библиотеки libatasmart
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description -n %{name}-devel
This subpackage contains headers, linkable library symlinks, pkg-config metadata,
and Vala bindings needed to develop software using libatasmart.

%description -l ru -n %{name}-devel
Подпакет devel содержит заголовочные файлы, библиотеки для линковки, метаданные
pkg-config и Vala-привязки, необходимые для разработки приложений, использующих
libatasmart.

%prep
%autosetup -n libatasmart-%{version}

%build
%configure --disable-static
%make_build

%install
%make_install
make docdir=%{buildroot}/usr/share/doc/libatasmart-0.19 install

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%doc %{_docdir}/%{name}-%{version}
%doc /usr/share/doc/libatasmart/README
/usr/sbin/skdump
/usr/sbin/sktest
%attr(0755,root,root) %{_libdir}/libatasmart.so.*

%files devel
/usr/include/atasmart.h
%{_libdir}/libatasmart.so
%{_libdir}/pkgconfig/libatasmart.pc
/usr/share/vala/vapi/atasmart.vapi

%changelog
* Fri Jan 09 2026 NiceOS Team <niceos@ncsgp.ru> - 0.19-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
