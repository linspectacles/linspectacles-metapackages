Name:           linspectacles
Version:        0.0.4
Release:        1%{?dist}
Summary:        LinSpectacles core workbench metapackage
License:        GPL-3.0-or-later
URL:            https://github.com/linspectacles/linspectacles-metapackages
Vendor:         LinSpectacles
Packager:       brunonlinespace
Source0:        %{name}-%{version}.tar.gz
BuildArch:      noarch

Recommends:     linspectacles-hub
Recommends:     linspectacles-modules

%description
linspectacles is the convenience metapackage for installing the LinSpectacles
Hub, with the complete official LinSpectacles Hub Modules set recommended for
normal installation.

This package contains no application, applet, Hub Module, helper or runtime
payload. The Hub and Modules remain separately packaged, versioned and
upgradeable. The Hub and Modules metapackages are recommended and may each be removed
independently while the composition metapackage remains installed.

%prep
%autosetup

%build
# Dependency-only metapackage; no build step is required.

%install
# No runtime payload is installed by this metapackage.

%files
%license LICENSE
%doc README.md

%changelog
* Sat Nov 28 2026 brunonlinespace - 0.0.4-1
- Change linspectacles-hub from Requires to Recommends.
- Keep linspectacles-modules as Recommends.
- Preserve default installation of Hub and Modules under standard DNF weak-dependency behavior while allowing either component to be removed independently.

* Tue Nov 17 2026 brunonlinespace - 0.0.3-1
- Keep linspectacles-hub as a required dependency.
- Change linspectacles-modules from Requires to Recommends so the Modules metapackage can be removed independently while remaining installed by default under standard DNF weak-dependency behavior.

* Mon Nov 16 2026 brunonlinespace - 0.0.2-1
- Move the metapackage source into the shared linspectacles-metapackages repository layout.
- Update the canonical source repository to linspectacles-metapackages.
- Keep the dependency contract unchanged: linspectacles-hub plus linspectacles-modules, without exact version pins.
- Keep linspectacles-applets and linspectacles-full as unimplemented sibling metapackages.

* Mon Nov 16 2026 brunonlinespace - 0.0.1-1
- Initial LinSpectacles core workbench metapackage.
- Require linspectacles-hub and linspectacles-modules without exact version pins.
- Include no application, applet, Module, helper or launcher runtime payload.
- Reserve the sibling package model for future linspectacles-applets and linspectacles-full metapackages.
