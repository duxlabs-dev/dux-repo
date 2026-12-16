%global debug_package %{nil}

Name:           dux-edit
Version:        0.1.0
Release:        1%{?dist}
Summary:        Text and document editor for the Dux Labs desktop

License:        MIT
URL:            https://github.com/duxlabs-dev/dux-edit
Source0:        dux-edit-%{version}.tar.gz
Source1:        https://github.com/duxlabs-dev/dux-edit/releases/download/v%{version}/dedit-linux-amd64.gz
Source2:        https://github.com/duxlabs-dev/dux-edit/releases/download/v%{version}/dedit-linux-arm64.gz

Requires:       (libdux-qt-runtime0 >= 0.4.3 or libdux-qt-runtime0-git >= 0.4.3)
Recommends:     libdux-qt-runtime0
Requires:       libQt6Quick6
Recommends:     polkit
Recommends:     hunspell
Recommends:     myspell-en_US

Conflicts:      dux-edit-git
Provides:       dedit = %{version}-%{release}

%description
Dux Edit is a text and document editor for Wayland that sits between a
scratchpad and an IDE: tabs, drafts that survive a restart, crash recovery,
syntax highlighting colored from the desktop theme, Markdown preview,
spellcheck and saving root-owned files through polkit. A Go core does the
document work and carries its own QML UI, run on dux-qt-runtime.

%prep
%setup -q -n dux-edit-%{version}
%ifarch x86_64
gunzip -c %{SOURCE1} > dedit
%endif
%ifarch aarch64
gunzip -c %{SOURCE2} > dedit
%endif
chmod +x dedit

%build
mkdir -p completions
./dedit completion bash > completions/dedit
./dedit completion zsh > completions/_dedit
./dedit completion fish > completions/dedit.fish

%install
install -Dm755 dedit %{buildroot}%{_bindir}/dedit

install -Dm644 assets/dev.duxlabs.edit.svg \
    %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/dev.duxlabs.edit.svg

install -Dm644 assets/dev.duxlabs.edit.desktop \
    %{buildroot}%{_datadir}/applications/dev.duxlabs.edit.desktop

install -Dm644 assets/dev.duxlabs.edit.metainfo.xml \
    %{buildroot}%{_datadir}/metainfo/dev.duxlabs.edit.metainfo.xml

install -Dm644 assets/dev.duxlabs.edit.policy \
    %{buildroot}%{_datadir}/polkit-1/actions/dev.duxlabs.edit.policy

install -Dm644 completions/dedit \
    %{buildroot}%{_datadir}/bash-completion/completions/dedit
install -Dm644 completions/_dedit \
    %{buildroot}%{_datadir}/zsh/site-functions/_dedit
install -Dm644 completions/dedit.fish \
    %{buildroot}%{_datadir}/fish/vendor_completions.d/dedit.fish

%files
%license LICENSE
%{_bindir}/dedit
%{_datadir}/applications/dev.duxlabs.edit.desktop
%{_datadir}/metainfo/dev.duxlabs.edit.metainfo.xml
%dir %{_datadir}/polkit-1
%dir %{_datadir}/polkit-1/actions
%{_datadir}/polkit-1/actions/dev.duxlabs.edit.policy
%dir %{_datadir}/icons/hicolor
%dir %{_datadir}/icons/hicolor/scalable
%dir %{_datadir}/icons/hicolor/scalable/apps
%{_datadir}/icons/hicolor/scalable/apps/dev.duxlabs.edit.svg
%dir %{_datadir}/bash-completion
%dir %{_datadir}/bash-completion/completions
%{_datadir}/bash-completion/completions/dedit
%dir %{_datadir}/zsh
%dir %{_datadir}/zsh/site-functions
%{_datadir}/zsh/site-functions/_dedit
%dir %{_datadir}/fish
%dir %{_datadir}/fish/vendor_completions.d
%{_datadir}/fish/vendor_completions.d/dedit.fish

%changelog
* Tue Nov 17 2026 Dux Labs <DuxLabsDev@gmail.com> - 0.1.0-1
- Initial stable package
