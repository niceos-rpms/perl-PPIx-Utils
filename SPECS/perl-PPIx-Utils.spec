Name:           perl-PPIx-Utils
Version:        0.004
Release:        1%{?dist}
BuildArch:      noarch

Summary:        Utility functions for PPI
Summary(ru):    Утилиты для работы с PPI

License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/PPIx-Utils/
Source0:        https://cpan.metacpan.org/authors/id/D/DB/DBOOK/PPIx-Utils-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl(ExtUtils::MakeMaker)

BuildRequires:  perl(B::Keywords) >= 1.09
BuildRequires:  perl(Data::Dumper)
BuildRequires:  perl(Exporter)
BuildRequires:  perl(File::Spec)
BuildRequires:  perl(PPI) >= 1.250
BuildRequires:  perl(PPI::Dumper)
BuildRequires:  perl(Scalar::Util)
BuildRequires:  perl(Test::More) >= 0.88

Requires:       perl(B::Keywords) >= 1.09
Requires:       perl(PPI) >= 1.250

# RU: Генераторы зависимостей могут добавить дубль без версии: perl(B::Keywords). Оставляем только версионированную зависимость.
# EN: Dependency generators may add an unversioned duplicate: perl(B::Keywords). Keep only the versioned requirement.
%global __requires_exclude %{?__requires_exclude:%__requires_exclude|}^perl\\(B::Keywords\\)$

%description
PPIx::Utils is a collection of utility functions for working with PPI documents.
The functions are organized into submodules and can be imported from the
appropriate submodule or via the main module.

%description -l ru
PPIx::Utils — набор утилитных функций для работы с PPI-документами (PPI разбирает
Perl-код в дерево). Функции сгруппированы по подмодулям; импортировать их можно
либо из конкретного подмодуля, либо через основной модуль.

%prep
%autosetup -n PPIx-Utils-%{version}

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1
%make_build

%install
%make_install

%perl_process_packlist
%perl_gen_filelist
# RU: Приводим права в порядок.
# EN: Normalize permissions.
%{_fixperms} -c %{buildroot}

%check
%make_build test

%files  -f %{name}.files
%license LICENSE
%doc Changes README

%changelog
* Fri Jan 16 2026 NiceOS Team <niceos@ncsgp.ru> - 0.004-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
