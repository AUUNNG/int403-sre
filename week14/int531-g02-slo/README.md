# int531-g02-slo — โครงสร้างชุดส่งงานกลุ่ม 02 (Bob)

## โครงสร้างไฟล์ (Index)

| ไฟล์ / โฟลเดอร์ | หน้าที่ |
| :--- | :--- |
| [INT531_ใบเตรียมก่อนเริ่ม_สัปดาห์SLO_Group02_Bob.docx](INT531_ใบเตรียมก่อนเริ่ม_สัปดาห์SLO_Group02_Bob.docx) | ใบเตรียมก่อนเริ่มที่กรอกครบส่วน Day 0 + ตารางข้อ 6 + ผลตรวจวันแรก |
| [INT531_ใบงาน_SLI_SLO_SLA_Monitoring_Group02_Bob.docx](INT531_ใบงาน_SLI_SLO_SLA_Monitoring_Group02_Bob.docx) | ใบงาน SLI, SLO, SLA ที่กรอกส่วน Phase A (ข้อ 2–4, 9–11, Day 1) แล้ว |
| [INT531_Lab_ทดสอบสถานการณ์ปัญหา_SLO_Group02_Bob.docx](INT531_Lab_ทดสอบสถานการณ์ปัญหา_SLO_Group02_Bob.docx) | คู่มือแล็บ Chaos Lab ที่กรอกผลทดสอบจริง (5.2, 5.3, สถานการณ์ 01–08) |
| [docs/day0_readiness.md](docs/day0_readiness.md) | ตารางแจ้งอาจารย์ (ข้อ 6 ใบเตรียมก่อนเริ่ม) และข้อมูลบริการบน `groot` |
| [docs/worksheet_sli_slo_sla.md](docs/worksheet_sli_slo_sla.md) | ใบงาน SLI, SLO, SLA ฉบับ Markdown |
| [docs/runbook.md](docs/runbook.md) | Runbook กฎแจ้งเตือน (`ErrorBudgetBurnFast`, `ServiceDownPage` ฯลฯ) |
| [docs/slo_conclusion.md](docs/slo_conclusion.md) | ข้อสรุปการปรับ SLO / SLA หลังทดลอง Chaos Lab |
| [monitoring/prometheus.yml](monitoring/prometheus.yml) | ตั้งค่า scrape กลุ่ม `g02` (`plane` พอร์ต `9105` และ `node` พอร์ต `9100`) |
| [monitoring/alertmanager.yml](monitoring/alertmanager.yml) | ตั้งค่า route แจ้งเตือน (`page` / `ticket`) |
| [monitoring/grafana-dashboard.json](monitoring/grafana-dashboard.json) | แดชบอร์ด Grafana 10 แผง (รวม Saturation จาก `node-exporter`) |
| [monitoring/rules/sli.rules.yml](monitoring/rules/sli.rules.yml) | Recording Rules พร้อมตัวกันหารศูนย์ (`> 0`) และ Saturation |
| [monitoring/rules/slo.alerts.yml](monitoring/rules/slo.alerts.yml) | กฎแจ้งเตือน Burn Rate และ `ServiceDownPage` |
| [monitoring/rules/slo.tests.yml](monitoring/rules/slo.tests.yml) | Unit test กฎแจ้งเตือนสำหรับ `promtool test rules` |
| [evidence/alerts.log](evidence/alerts.log) | หลักฐานการยิง Alert จริง (`firing` และ `resolved`) |
| [evidence/chaos_results.json](evidence/chaos_results.json) | ผลวัดดิบของ 5.2 และสถานการณ์ 01–08 |
| [evidence/sc10_results.json](evidence/sc10_results.json) | ผลวัดดิบของสถานการณ์ 10 (`Mixed`) |
| [evidence/plane_loadtest.log](evidence/plane_loadtest.log) | ผลทดสอบโหลด `loadgen.py` (`20 rps`, `602` คำขอ) บน Plane (`2026-12-06`) |
| [evidence/plane_loadtest_20261209_flat40.log](evidence/plane_loadtest_20261209_flat40.log) | ผลทดสอบโหลด `flat 40 rps` (`2,397` คำขอ) บน Plane (`2026-12-09`) |
| [evidence/plane_loadtest_20261209_wave40.log](evidence/plane_loadtest_20261209_wave40.log) | ผลทดสอบโหลด `wave 40 rps` (`3,303` คำขอ) บน Plane (`2026-12-09`) |
| [evidence/plane_loadtest_20261209_ramp40.log](evidence/plane_loadtest_20261209_ramp40.log) | ผลทดสอบโหลด `ramp 8->80 rps` (`2,634` คำขอ) บน Plane (`2026-12-09`) |
| [evidence/plane_loadtest_20261209_metrics.json](evidence/plane_loadtest_20261209_metrics.json) | ค่า PromQL ก่อน-ระหว่าง-หลังทดสอบโหลดทั้ง 3 รูปแบบ (`2026-12-09`) |
| [evidence/baseline_7d_20261203_20261209.json](evidence/baseline_7d_20261203_20261209.json) | สรุปค่าพื้นฐาน 7 วันล่าสุด (`2026-12-03` ถึง `2026-12-09`, `1,930` จุด) |
| [evidence/baseline_14d_summary.json](evidence/baseline_14d_summary.json) | สรุปค่าพื้นฐานรายวันตลอด 11 วันแรก (`3,349` จุด) จาก Prometheus |
| [evidence/daily-collect.log](evidence/daily-collect.log) | บันทึกผลตรวจประจำวันจาก `int531-check-collecting.timer` |
| [evidence/screenshots/plane_7d_baseline.png](evidence/screenshots/plane_7d_baseline.png) | กราฟค่าพื้นฐาน 11 วันของ Plane (ฝังในใบงาน `.docx` แล้ว) |
| [scripts/docx_helpers.py](scripts/docx_helpers.py) | ฟังก์ชันกลางสำหรับกรอกและตรวจฟอนต์ `.docx` |
| [scripts/fill_readiness_docx.py](scripts/fill_readiness_docx.py) | สคริปต์กรอกใบเตรียมก่อนเริ่มจาก `template_readiness.docx` |
| [scripts/fill_worksheet_docx.py](scripts/fill_worksheet_docx.py) | สคริปต์กรอกใบงาน SLI/SLO/SLA จาก `template_worksheet.docx` |
| [scripts/fill_docx.py](scripts/fill_docx.py) | สคริปต์กรอกคู่มือ Chaos Lab จาก `template_chaos_lab.docx` |
| [scripts/collect_7d_summary.py](scripts/collect_7d_summary.py) | สคริปต์ดึงสรุปค่าพื้นฐานรายวันและ 7 วันจาก Prometheus |

## รายการที่เสร็จแล้วและคงเหลือ
- เอกสาร Word ทั้ง 3 ฉบับกรอกข้อมูลจริงครบแล้ว (คงฟอนต์ `TH SarabunPSK` และขนาดเดิม พร้อมฝังกราฟในใบงาน)
- คงเหลือเฉพาะติ๊กข้อ 7 ในใบเตรียมก่อนเริ่มหลังส่งตารางข้อ 6 ให้อาจารย์ และแนบภาพหน้าจอ UI เพิ่มเติมใน `evidence/screenshots/` หากต้องการ
