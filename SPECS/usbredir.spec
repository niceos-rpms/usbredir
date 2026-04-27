%global         _disable_static  1

Name:           usbredir
Version:        0.15.0
Release:        1%{?dist}
Summary:        USB network redirection protocol libraries
Summary(ru):    Библиотеки протокола перенаправления USB по сети

License:        LGPL-2.1-or-later
URL:            https://gitlab.freedesktop.org/spice/usbredir
Source0:        %{name}-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  gcc
BuildRequires:  meson
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(gio-unix-2.0) >= 2.44
BuildRequires:  pkgconfig(glib-2.0) >= 2.44
BuildRequires:  pkgconfig(libusb-1.0) >= 1.0.9

%description
usbredir is a protocol for redirecting USB traffic from a single USB device to a
different (virtual) machine than the one to which the USB device is attached.
This package provides libraries to implement support for usbredir (parser and
host side).

%description -l ru
usbredir — протокол для перенаправления USB-трафика от отдельного USB-устройства
на другую (виртуальную) машину, отличную от той, к которой устройство подключено.
Пакет предоставляет библиотеки для реализации поддержки usbredir (парсер и сторона хоста).

%package        -n lib%{name}
Summary:        USB network redirection protocol libraries
Summary(ru):    Библиотеки протокола перенаправления USB по сети

%description -n lib%{name}
usbredir is a protocol for redirecting USB traffic from a single USB device to a
different (virtual) machine than the one to which the USB device is attached.
This subpackage contains the shared libraries used by applications.

%description -l ru -n lib%{name}
usbredir — протокол для перенаправления USB-трафика от отдельного USB-устройства
на другую (виртуальную) машину, отличную от той, к которой устройство подключено.
Этот подпакет содержит разделяемые библиотеки, используемые приложениями.

%package        -n lib%{name}-devel
Summary:        Development files for %{name}
Summary(ru):    Файлы для разработки %{name}
Requires:       lib%{name} = %{version}-%{release}

%description -n lib%{name}-devel
The lib%{name}-devel package contains headers and pkg-config files for developing
applications that use %{name} libraries.

%description -l ru -n lib%{name}-devel
Пакет lib%{name}-devel содержит заголовочные файлы и файлы pkg-config для разработки
приложений, использующих библиотеки %{name}.

%package        tools
Summary:        usbredir utility tools
Summary(ru):    Утилиты usbredir
Requires:       lib%{name} = %{version}-%{release}

%description -n %{name}-tools
This subpackage provides the usbredirect utility which uses libusbredirhost to
export a USB device for use in another (virtual) machine.

%description -l ru -n %{name}-tools
Этот подпакет содержит утилиту usbredirect, использующую libusbredirhost для экспорта
USB-устройства с целью использования на другой (виртуальной) машине.

%prep
%autosetup -n %{name}-%{name}-%{version}

%build
%meson
%meson_build

%install
%meson_install

%ldconfig_scriptlets -n lib%{name}

%files
%license COPYING*
%doc README.md ChangeLog.md

%files -n lib%{name}
%license COPYING*
%doc README.md ChangeLog.md
%{_libdir}/*.so.*

%files -n lib%{name}-devel
%doc docs/usb-redirection-protocol.md docs/multi-thread.md
%{_includedir}/*.h
%{_libdir}/*.so
%{_libdir}/pkgconfig/*.pc

%files -n %{name}-tools
%{_bindir}/usbredirect
%{_mandir}/man1/usbredirect.1*

%changelog
* Tue Jan 13 2026 NiceOS Team <niceos@ncsgp.ru> - 0.15.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
