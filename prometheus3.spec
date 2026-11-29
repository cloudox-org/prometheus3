%global debug_package %{nil}

Name: prometheus3
Version: 3.13.5
Release: 1%{?dist}
Summary: Prometheus monitoring system and time series database
License: ASL 2.0
URL:     https://prometheus.io
Provides: prometheus

Source0: https://github.com/prometheus/prometheus/releases/download/v%{version}/prometheus-%{version}.linux-amd64.tar.gz
Source1: %{name}.service
Source2: %{name}.default

%{?systemd_requires}
Requires(pre): shadow-utils

%description
Prometheus is a systems and service monitoring system. It collects metrics from
configured targets at given intervals, evaluates rule expressions, displays the
results, and can trigger alerts if some condition is observed to be true.

%prep
%setup -q -n prometheus-%{version}.linux-amd64

%build
/bin/true

%install
mkdir -vp %{buildroot}%{_sharedstatedir}/prometheus
install -D -m 755 prometheus %{buildroot}%{_bindir}/prometheus
install -D -m 755 promtool %{buildroot}%{_bindir}/promtool
install -D -m 644 prometheus.yml %{buildroot}%{_sysconfdir}/prometheus/prometheus.yml
install -D -m 644 %{SOURCE1} %{buildroot}%{_unitdir}/prometheus.service
install -D -m 644 %{SOURCE2} %{buildroot}%{_sysconfdir}/default/prometheus

%pre
getent group prometheus >/dev/null || groupadd -r prometheus
getent passwd prometheus >/dev/null || \
useradd -r -g prometheus -d %{_sharedstatedir}/prometheus -s /sbin/nologin -c "Prometheus services" prometheus
exit 0

%post
%systemd_post prometheus.service

%preun
%systemd_preun prometheus.service

%postun
%systemd_postun prometheus.service

%files
%defattr(-,root,root,-)
%{_bindir}/prometheus
%{_bindir}/promtool
%config(noreplace) %{_sysconfdir}/prometheus/prometheus.yml
%{_unitdir}/prometheus.service
%config(noreplace) %{_sysconfdir}/default/prometheus
%dir %attr(755, prometheus, prometheus)%{_sharedstatedir}/prometheus

%changelog
* Sat Nov 28 2026 Ivan Garcia <igarcia@cloudox.org> - 3.13.5-1
- Update to 3.13.5
- Publish RPMs as GitHub release assets instead of copying them over SSH
- Stay on the 3.13 Long Term Support (LTS) release stream
- [SECURITY] Update CA certificates to distrust "emSign ECC Root CA - G3" and "Comodo AAA Services root"
- [SECURITY] Build with Go 1.26.10 to fix vulnerabilities in net/http, net/textproto, crypto/tls and html/template
- [SECURITY] Bump golang.org/x/net to v0.60.0 to fix HTTP/2 vulnerabilities
- [SECURITY] Bump OpenTelemetry to v1.45.0 to fix exporter endpoint URLs leaking into info logs
- [CHANGE] Building Prometheus now requires Go 1.26 or later
- 3.13.4: [SECURITY] Bump google.golang.org/grpc to v1.83.1 (GO-2026-6348) #19834
- 3.13.4: [SECURITY] UI: Update vulnerable npm dependencies #19834
- 3.13.4: [BUGFIX] Agent: Ignore unknown WAL record types to allow rolling back from newer versions #19814
- 3.13.4: [BUGFIX] Federation: Fix corruption of float native histograms #19679
- 3.13.4: [BUGFIX] Scrape: Fix failing scrapes of protobuf float histograms with zero counts #19682
- 3.13.3: [SECURITY] Bump github.com/klauspost/compress to v1.18.7 and golang.org/x/crypto to v0.55.0
- 3.13.3: [BUGFIX] Docker SD: Fix panic in Docker Swarm discovery for plugin/network-attachment services #19102
- 3.13.3: [BUGFIX] PromQL: Fix case-insensitive regex label matchers silently dropping values #19167
- 3.13.3: [BUGFIX] Scrape: Fix scrape manager spinning at 100% CPU on shutdown #19149
- 3.13.3: [BUGFIX] Alerting: Fix 100% CPU usage on shutdown #17859
- 3.13.3: [BUGFIX] TSDB: Fix out-of-order queries blocking compaction for hours #19013
- 3.13.3: [BUGFIX] TSDB: Fix deleted series causing missing samples and errors after restart #19140
- 3.13.3: [BUGFIX] TSDB: Fix goroutine and file handle leaks when failing to open a corrupt TSDB #18291
- 3.13.2: [SECURITY] Bump golang.org/x/text to v0.39.0 (CVE-2026-56852) and grpc to v1.82.1 #19290
- 3.13.2: [BUGFIX] PromQL: Preallocate the active query tracker file to avoid SIGBUS on full disk #19289
* Sun Aug 02 2026 Ivan Garcia <igarcia@cloudox.org> - 3.13.1-1
- Update Prometheus to 3.13.1
- This is a Long Term Support LTS release
* Thu Jul 23 2026 Ivan Garcia <igarcia@cloudox.org> - 3.13.0-1
- Update Prometheus to 3.13.0
- This is a Long Term Support LTS release
* Sat Jun 13 2026 Ivan Garcia <igarcia@cloudox.org> - 3.5.3-1
- Update Prometheus to 3.5.3
- This release fixes multiple security issues
* Wed Feb 18 2026 Ivan Garcia <igarcia@cloudox.org> - 3.5.1-1
- Update to Prometheus 3.5.1 (LTS Version)
- Initial packaging for the 3.5 LTS release stream
