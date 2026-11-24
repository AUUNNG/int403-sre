# INT531 SRE Lab — Group 02 (Bob) Implementation Summary

- **Group**: 02 (Bob)
- **Members**:
  - นายภัคพล ธีรชัยศุภกิจ
  - นายยุทธภูมิ ฮาบพนม (ผู้บันทึก / Change Owner)
  - นายศุภฤกษ์ กมลเนตร (Technical Reviewer)
- **Infrastructure**:
  - Proxmox Host: `10.13.104.202` (`bob`, Compute Node Bay 14), Pre-lab Snapshot: `pre-sre-lab` on VM `100` (`grp02-ubuntu-01`)
  - Group VM (`groot`): `10.13.104.136`, 4 vCPU, 16 GB RAM, 50 GB Disk (`large` tier)

---

## 1. Day 0 Readiness Table (ใบเตรียมก่อนเริ่ม — ข้อ 6)

| รายการ | คำตอบของกลุ่ม |
| :--- | :--- |
| กลุ่มที่ | 02 (Bob) |
| เลือกวัดอะไร | ☑ แอปของกลุ่มเอง ☐ บริการเดโม |
| ถ้าเป็นแอปของกลุ่ม ชื่ออะไร | Plane (Self-hosted Project Management) |
| มาจากงานไหน | ☐ Integrated Project ☐ Capstone ☑ อื่น ระบบบริหารจัดการงานของกลุ่มบน VM |
| แอปทำอะไร อธิบายหนึ่งบรรทัด | เว็บและ API สำหรับบริหารจัดการโปรเจกต์ Issue และงานของทีม (Makeplane v1.5.0) |
| รันอยู่ที่ VM ไหน IP อะไร พอร์ตอะไร | VM `grp02-ubuntu-01` (`groot`), IP `10.13.104.136`, พอร์ต `8080` (probe metrics พอร์ต `9105`) |
| ชื่อป้าย service ที่ใช้ | `plane` |
| โหมดที่ติดตั้ง | ☐ demo ☑ byo |
| เริ่มเก็บข้อมูลเมื่อ วันที่และเวลา | 2026-11-25 01:47 น. (+07:00) / 2026-11-24 18:47 UTC |
| ครบ 7 วันวันที่ | 2026-12-02 01:47 น. (+07:00) |
| ติดตั้ง Prometheus ด้วยหรือไม่ | ☑ ใช่ (Prometheus `:9090`, Alertmanager `:9093`, Grafana `:3000`) ☐ ไม่ |
| ผู้รับผิดชอบตรวจประจำวัน | นายยุทธภูมิ ฮาบพนม (และตั้ง `int531-check-collecting.timer` รันอัตโนมัติทุกวันเวลา 09:00 น.) |

---

## 2. Services Running on `groot` (`10.13.104.136`)

- `plane-app-*` (12 Docker containers, `RestartPolicy=always`, API probed at `http://localhost:8080/api/instances/`)
- `int531-probe.service` (`systemd --user`, `Linger=yes`, probing `http://localhost:8080/api/instances/` every `1s`, metrics at `:9105/metrics`)
- `int531-alert-sink.service` (`systemd --user`, webhook sink at `:9199` logging to `~/int531-slo-chaos-lab/alerts.log`)
- `int531-check-collecting.timer` (`systemd --user`, daily `02:00 UTC` / `09:00 +07`, logging to `~/int531-slo-chaos-lab/logs/daily-collect.log`)
- `int531-prometheus` (`:9090`, 30d retention, `--web.enable-lifecycle`)
- `int531-alertmanager` (`:9093`)
- `int531-grafana` (`:3000`, pre-provisioned Prometheus datasource & INT531 SLO dashboard)

---

## 3. Deliverables & Completeness Review

### Completed Artifacts in `week14/int531-g02-slo/`
- [INT531_Lab_ทดสอบสถานการณ์ปัญหา_SLO_Group02_Bob.docx](file:///config/5-2569/int403-sre/week14/int531-g02-slo/INT531_Lab_ทดสอบสถานการณ์ปัญหา_SLO_Group02_Bob.docx) — Filled with observed measurements preserving `TH SarabunPSK` font & original sizes
- [fill_docx.py](file:///config/5-2569/int403-sre/week14/int531-g02-slo/fill_docx.py) — Reproducible `.docx` generator script
- [prometheus.yml](file:///config/5-2569/int403-sre/week14/int531-g02-slo/prometheus.yml), [sli.rules.yml](file:///config/5-2569/int403-sre/week14/int531-g02-slo/sli.rules.yml), [slo.alerts.yml](file:///config/5-2569/int403-sre/week14/int531-g02-slo/slo.alerts.yml), [alertmanager.yml](file:///config/5-2569/int403-sre/week14/int531-g02-slo/alertmanager.yml), [grafana-dashboard.json](file:///config/5-2569/int403-sre/week14/int531-g02-slo/grafana-dashboard.json)
- [runbook.md](file:///config/5-2569/int403-sre/week14/int531-g02-slo/runbook.md) — Includes 2+ `page`-level alert sections (`burn-fast`, `service-down`)
- [alerts.log](file:///config/5-2569/int403-sre/week14/int531-g02-slo/alerts.log) — Verified live `firing` and `resolved` events for `ErrorBudgetBurnFast` plus `ErrorBudgetExhausted`
- [chaos_results.json](file:///config/5-2569/int403-sre/week14/int531-g02-slo/chaos_results.json) — Raw captured outputs for Section 5.2 and Scenarios `01`–`08`
- [slo_conclusion.md](file:///config/5-2569/int403-sre/week14/int531-g02-slo/slo_conclusion.md) — Half-page SLO/SLA adjustment conclusion

### Remaining Items Requiring Human / Time-Elapsed Action
1. **7-Day Baseline Clock**: Wait for 7 full days of collection (`2026-11-25` to `2026-12-02`) before filling final SLO/SLA numbers in `ใบงาน SLI, SLO, SLA`.
2. **Screenshots (`ภาพหน้าจอขณะเกิดเหตุ`)**: Capture Grafana/Prometheus UI screenshots (`http://10.13.104.136:3000` & `:9090`) if required visually alongside the metrics.
3. **Scenario 10 Blind Drill (`10 วินิจฉัยเอง`)**: Have one member run `ADMIN_URL=http://localhost:18080/admin/fault bash scenarios/run.sh 10` (with `demo_service.py --port 18080` + `loadgen.py`) while another member diagnoses solely via Grafana + `runbook.md` without reading `scenarios/run.sh`.
4. **Source `.docx` Templates for Readiness & Worksheet**: Provide `.docx` source files for `ใบเตรียมก่อนเริ่ม` and `ใบงาน SLI, SLO, SLA` when ready to fill them in the same format-preserving pipeline.
