# int531-g02-slo — โครงสร้างชุดส่งงานกลุ่ม 02 (Bob)

## โครงสร้างไฟล์ (Index)

| ไฟล์ / โฟลเดอร์ | หน้าที่ |
| :--- | :--- |
| [INT531_Lab_ทดสอบสถานการณ์ปัญหา_SLO_Group02_Bob.docx](INT531_Lab_ทดสอบสถานการณ์ปัญหา_SLO_Group02_Bob.docx) | คู่มือแล็บ Chaos Lab ที่กรอกผลทดสอบจริง (5.2, 5.3, สถานการณ์ 01–08) |
| [docs/day0_readiness.md](docs/day0_readiness.md) | ตารางแจ้งอาจารย์ (ข้อ 6 ใบเตรียมก่อนเริ่ม) และข้อมูลบริการบน `groot` |
| [docs/runbook.md](docs/runbook.md) | Runbook กฎแจ้งเตือน (`ErrorBudgetBurnFast`, `ServiceDownPage` ฯลฯ) |
| [docs/slo_conclusion.md](docs/slo_conclusion.md) | ข้อสรุปการปรับ SLO / SLA หลังทดลอง Chaos Lab |
| [monitoring/prometheus.yml](monitoring/prometheus.yml) | ตั้งค่า scrape กลุ่ม `g02` (`plane` พอร์ต `9105`) |
| [monitoring/alertmanager.yml](monitoring/alertmanager.yml) | ตั้งค่า route แจ้งเตือน (`page` / `ticket`) |
| [monitoring/grafana-dashboard.json](monitoring/grafana-dashboard.json) | แดชบอร์ด Grafana 10 แผง |
| [monitoring/rules/sli.rules.yml](monitoring/rules/sli.rules.yml) | Recording Rules สำหรับ SLI และ Error Budget |
| [monitoring/rules/slo.alerts.yml](monitoring/rules/slo.alerts.yml) | กฎแจ้งเตือน Burn Rate และ `ServiceDownPage` |
| [evidence/alerts.log](evidence/alerts.log) | หลักฐานการยิง Alert จริง (`firing` และ `resolved`) |
| [evidence/chaos_results.json](evidence/chaos_results.json) | ผลวัดดิบของ 5.2 และสถานการณ์ 01–08 |
| [evidence/screenshots/](evidence/screenshots/) | โฟลเดอร์สำหรับเก็บภาพหน้าจอ Grafana / Prometheus |
| [scripts/fill_docx.py](scripts/fill_docx.py) | สคริปต์สร้าง `.docx` จาก `template_chaos_lab.docx` |

## รายการที่รอทำต่อ (ตามเวลาจริง / ร่วมกันในทีม)
- ส่งตารางใน [docs/day0_readiness.md](docs/day0_readiness.md) ให้อาจารย์ และรอเก็บข้อมูลครบ 7 วัน (`2026-11-25` ถึง `2026-12-02`)
- ทดสอบสถานการณ์ 10 (`ADMIN_URL=http://localhost:18080/admin/fault bash scenarios/run.sh 10`) แบบไม่เปิดสคริปต์แล้วเติมตาราง 7.8
- แคปภาพหน้าจอ Grafana (`http://10.13.104.136:3000`) / Prometheus (`http://10.13.104.136:9090`) ใส่ใน `evidence/screenshots/`
- กรอก `ใบเตรียมก่อนเริ่ม` และ `ใบงาน SLI, SLO, SLA` เมื่อครบ 7 วัน (หากมี `.docx` ต้นฉบับ)
