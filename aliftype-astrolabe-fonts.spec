%global fontname astrolabe
%global fontconf 64-%{fontname}.conf

Name:           aliftype-%{fontname}-fonts
Version:        1.00
Release:        1%{?dist}
Summary:        A modern Kufic Arabic typeface
License:        OFL
URL:            https://github.com/aliftype/astrolabe
# Updated with capital 'A' to match your verified link
Source0:        https://github.com/aliftype/astrolabe/releases/download/v%{version}/Astrolabe-%{version}.zip

BuildArch:      noarch
BuildRequires:  unzip
BuildRequires:  fontpackages-devel
Requires:       fontpackages-filesystem

%description
Astrolabe is a modern Kufic typeface designed by Alif Type.
It blends traditional Kufic geometry with contemporary 
readability, making it ideal for display and titling.

%prep
# Matches the folder 'Astrolabe-1.00' inside your zip
%setup -q -n Astrolabe-%{version}

%build
# No compilation required

%install
install -m 0755 -d %{buildroot}%{_fontdir}
# Using .ttf as confirmed by your 'ls' command
install -m 0644 -p *.ttf %{buildroot}%{_fontdir}

%_font_pkg *.ttf

%license LICENSE
%doc README.md
