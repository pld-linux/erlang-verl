Summary:	SemVer2 version and requirements parsing for Erlang
Name:		erlang-verl
Version:	1.1.1
Release:	1
License:	Apache v2
Group:		Development/Languages
Source0:	https://repo.hex.pm/tarballs/verl-%{version}.tar
# Source0-md5:	da68cacec8c9c105a4a3e1be0b0a88eb
# Local patch: disable dev-only project plugins (docs/lint/format/test helpers)
# so the package builds offline/reproducibly without changing runtime behavior.
Patch0:		disable-project-plugins.patch
URL:		https://hex.pm/packages/verl
BuildRequires:	erlang >= 2:17
BuildRequires:	erlang-rebar3
BuildRequires:	rpmbuild(macros) >= 2.035
Requires:	erlang >= 2:17
BuildArch:	noarch
%{?erlang_requires}
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
SemVer2 version and requirements parsing for Erlang.

%prep
%setup -q -T -c -a 0 -n verl-%{version}
tar -xzf contents.tar.gz
%patch -P0 -p1
rm -f rebar.lock

%build
rebar3 compile

%install
rm -rf $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT%{_libdir}/erlang/lib/verl-%{version}
cp -rp _build/default/lib/verl/* $RPM_BUILD_ROOT%{_libdir}/erlang/lib/verl-%{version}

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc LICENSE README.md
%{_libdir}/erlang/lib/verl-%{version}
