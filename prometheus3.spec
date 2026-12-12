%global debug_package %{nil}

Name: prometheus3
Version: 3.13.7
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
* Sat Dec 12 2026 Ivan Garcia <igarcia@cloudox.org> - 3.13.7-1
- Update to 3.13.7 (LTS)
- 3.13.7:
- [BUGFIX] Container images: Set `--platform` on per-arch Docker builds so non-amd64 images build and publish properly. #19437
- 3.13.6:
- [SECURITY] Build with Go 1.26.11 to fix a vulnerability in `net/http` (GO-2026-6859).
- [SECURITY] Bump golang.org/x/net to v0.62.0 to fix HTML parsing vulnerabilities (GO-2026-6860, GO-2026-6866).
- [SECURITY] Bump OpenTelemetry to v1.47.0 to fix an AttributeValueLengthLimit bypass and W3C baggage parsing memory amplification (GO-2026-6974, GO-2026-6975).
- [SECURITY] Bump github.com/klauspost/compress to v1.20.2 to fix a panic on two-block frames (GO-2026-6865).
- [SECURITY] Bump google.golang.org/grpc to v1.83.2 to fix a server panic on missing authority or Host headers (GO-2026-6443).
- [SECURITY] UI: Fix open redirect in the `/graph` compatibility redirect, where `..` segments in the query string were resolved into the redirect target. #20055
- [BUGFIX] PromQL: Fix regex matchers returning false-positive matches when a capturing group is directly adjacent to a literal, e.g. `.*\|(foo)\|.*`. #19516
- [BUGFIX] TSDB: Fix loss of out-of-order samples when a WAL checkpoint drops a series record that the out-of-order write-behind log still needs. #19737
- [BUGFIX] TSDB: Keep head chunk file numbering monotonic across truncation, so out-of-order samples are not lost after a restart on a low-volume server. #20149
- [BUGFIX] TSDB: Preserve mapped chunks when WAL replay merges multiple references for the same series, preventing missing out-of-order samples and duplicate in-order chunks after restart. #19805
- [BUGFIX] TSDB: Fix queries that seek within a head chunk returning samples committed after the query started. #19854
- [BUGFIX] Remote write: Fix a panic on config reload after an earlier reload failed. #20106
- [BUGFIX] HTTP: Avoid truncating compressed responses when handlers set Content-Length. #19661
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
