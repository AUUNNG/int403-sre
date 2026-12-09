#!/usr/bin/env python3
"""Fill INT531 SLI/SLO/SLA Worksheet .docx template (Phase A) preserving fonts/sizes."""

from pathlib import Path
import docx
from docx.shared import Inches
from docx_helpers import (
    replace_ellipsis_runs,
    set_cell_text,
    set_paragraph_text,
    verify_font_preservation,
)


HERE = Path(__file__).resolve().parent
TEMPLATE = HERE / "template_worksheet.docx"
OUTPUT = HERE.parent / "INT531_ใบงาน_SLI_SLO_SLA_Monitoring_Group02_Bob.docx"
CHART_PATH = HERE.parent / "evidence" / "screenshots" / "plane_7d_baseline.png"


def main() -> None:
    doc = docx.Document(str(TEMPLATE))

    # P[4]: กลุ่มที่ ………… สมาชิก ………………………………………………………………………
    replace_ellipsis_runs(
        doc.paragraphs[4],
        [
            "02 (Bob)",
            "นายภัคพล ธีรชัยศุภกิจ, นายยุทธภูมิ ฮาบพนม, นายศุภฤกษ์ กมลเนตร",
        ],
    )
    # P[5]: วันที่เริ่ม ………………… กำหนดส่ง ………………… ผู้ตรวจ ………………… (keep ผู้ตรวจ blank)
    replace_ellipsis_runs(doc.paragraphs[5], ["3 ธ.ค. 2569", "9 ธ.ค. 2569"])

    # Table 0: Deliverables checklist (all 9 items completed)
    for r_idx in range(1, 10):
        set_cell_text(doc.tables[0].rows[r_idx].cells[0], "☑")

    # Table 2: Section 2 SLI / SLO / SLA definitions
    t2 = doc.tables[2]
    set_cell_text(t2.rows[0].cells[0], "☑")
    set_cell_text(
        t2.rows[1].cells[1],
        "ตัวเลขที่วัดได้จริงจากมุมมองผู้ใช้ในระบบ เช่น สัดส่วนคำขอที่ Plane ตอบสำเร็จและเร็วกว่า 1 วินาที "
        "เพื่อสะท้อนคุณภาพการใช้งานจริง ไม่ใช่ค่า CPU หรือ RAM ของเครื่อง",
    )
    set_cell_text(
        t2.rows[2].cells[1],
        "เป้าหมายความน่าเชื่อถือภายในที่ทีมวิศวกรรมและเจ้าของบริการตั้งร่วมกันบน SLI "
        "เพื่อใช้กำหนด Error Budget และการตัดสินใจปล่อยงาน",
    )
    set_cell_text(
        t2.rows[3].cells[1],
        "คำมั่นสัญญากับผู้ใช้ภายนอกที่มีผลผูกพันหรือบทลงโทษหากทำไม่ได้ตามเป้า "
        "โดยต้องตั้งให้หลวมกว่า SLO เสมอเพื่อให้ทีมมีช่องว่างเวลาสำหรับแก้ไขก่อนผิดสัญญา",
    )

    # Table 3: Section 3.1 Users & Critical User Journeys
    t3 = doc.tables[3]
    journeys = [
        (
            "1",
            "สมาชิกกลุ่ม 02 และทีมพัฒนา Capstone",
            "เปิดเว็บ Plane เพื่อตรวจสอบ Workspace, อัปเดตสถานะ Issue และติดตามงานประจำวัน",
            "ไม่สามารถติดตามงานที่ค้างหรืออัปเดตความคืบหน้าของโปรเจกต์ได้",
        ),
        (
            "2",
            "Change Owner (นายยุทธภูมิ ฮาบพนม)",
            "เปิดดู/บันทึกงานเปลี่ยนแปลง (CR) และเหตุขัดข้อง (Incident) บนกระดานงาน",
            "ขาดข้อมูลอ้างอิงระหว่างปฏิบัติงานหรือแก้ไขเหตุขัดข้อง",
        ),
        (
            "3",
            "Technical Reviewer / Inventory Lead",
            "ตรวจสอบสถานะ Task และแนบหลักฐานการตรวจรับระบบผ่านหน้าเว็บและ API",
            "ประเมินความพร้อมและตรวจสอบงานล่าช้ากว่ากำหนด",
        ),
    ]
    for r_idx, row_vals in enumerate(journeys, start=2):
        for c_idx, val in enumerate(row_vals):
            set_cell_text(t3.rows[r_idx].cells[c_idx], val)

    # P[26], P[27]: Section 3.2 Selected journey & reason
    replace_ellipsis_runs(
        doc.paragraphs[26],
        ["การเข้าถึงหน้าหลักและโหลดข้อมูล Instance/Workspace ของ Plane (GET /api/instances/ ที่ 10.13.104.136:8080)"],
    )
    replace_ellipsis_runs(
        doc.paragraphs[27],
        [
            "เป็นจุดเริ่มต้นของทุก Critical User Journey ใน Plane เพราะทุกการใช้งานต้องผ่าน Proxy, Backend API "
            "และฐานข้อมูล PostgreSQL หากจุดนี้ล่มหรือช้า ผู้ใช้ทุกกลุ่มจะใช้งานต่อไม่ได้ทันที "
            "และการตรวจด้วย HTTP GET ไม่ทำให้ข้อมูลเสียหาย",
        ],
    )

    # Table 6: Section 4.3 Two SLIs
    t6 = doc.tables[6]
    sli_rows = [
        (1, "Availability", "Latency"),
        (
            2,
            "สัดส่วนคำขอตรวจสอบความพร้อมของบริการ Plane (GET /api/instances/) ที่ตอบกลับสำเร็จโดยไม่เกิดข้อผิดพลาดฝั่งเซิร์ฟเวอร์ (HTTP non-5xx)",
            "สัดส่วนคำขอตรวจสอบความพร้อมของบริการ Plane (GET /api/instances/) ที่ตอบกลับภายในเวลาไม่เกิน 1.0 วินาที",
        ),
        (
            3,
            'คำขอได้รับ HTTP Status Code 200 (code!~"5..", code!="0", ตรวจด้วย --expect 200)',
            'คำขอที่เสร็จสิ้นภายในไม่เกิน 1.0 วินาที (bucket le="1.0")',
        ),
        (
            4,
            "คำขอทั้งหมดที่ int531-probe ยิงไปยัง GET /api/instances/ ยกเว้นช่วงบำรุงรักษาที่แจ้งล่วงหน้า",
            "คำขอทั้งหมดที่ int531-probe ยิงไปยัง GET /api/instances/ และบันทึกค่าเวลาตอบกลับได้",
        ),
        (
            5,
            "☐ ฝั่งเซิร์ฟเวอร์ ☐ ฝั่งผู้ใช้ ☑ จาก Load Balancer (plane-app-proxy-1 :8080 ผ่าน probe :9105)",
            "☐ ฝั่งเซิร์ฟเวอร์ ☐ ฝั่งผู้ใช้ ☑ จาก Load Balancer (plane-app-proxy-1 :8080 ผ่าน probe :9105)",
        ),
        (
            6,
            "หน้าต่าง 5m (เฝ้าระวัง), 30m/1h/6h (Burn Rate) และสรุปรายวันสำหรับ 7d/30d",
            "หน้าต่าง 5m, 1h และสรุปรายวันสำหรับ 7d/30d",
        ),
        (
            7,
            'http_requests_total{service="plane", code="..."}',
            'http_request_duration_seconds_bucket{service="plane", le="1.0"} และ _count',
        ),
    ]
    for r_idx, v1, v2 in sli_rows:
        set_cell_text(t6.rows[r_idx].cells[1], v1)
        set_cell_text(t6.rows[r_idx].cells[2], v2)

    # P[44], P[46]: Section 4.4 PromQL (already styled 'Source Code')
    set_paragraph_text(
        doc.paragraphs[44],
        'sum by (service) (rate(http_requests_total{service="plane",code!~"5..",code!="0"}[5m]))\n'
        "  /\n"
        '(sum by (service) (rate(http_requests_total{service="plane"}[5m])) > 0)',
    )
    set_paragraph_text(
        doc.paragraphs[46],
        'sum by (service) (rate(http_request_duration_seconds_bucket{service="plane",le="1.0"}[5m]))\n'
        "  /\n"
        '(sum by (service) (rate(http_request_duration_seconds_count{service="plane"}[5m])) > 0)',
    )

    # Table 7: Section 4.4 PromQL verification checklist
    for r_idx in (1, 2, 3):
        set_cell_text(doc.tables[7].rows[r_idx].cells[0], "☑")

    # Table 8: Section 5.1 7-day collection checklist
    for r_idx in (1, 2, 3):
        set_cell_text(doc.tables[8].rows[r_idx].cells[0], "☑")

    # P[53] + P[54]: Embed 7-day/11-day baseline chart
    for r in doc.paragraphs[53].runs:
        if "☐" in r.text:
            r.text = "☑ แนบแล้ว (evidence/screenshots/plane_7d_baseline.png)"
    if CHART_PATH.exists():
        doc.paragraphs[54].add_run().add_picture(str(CHART_PATH), width=Inches(6.0))

    # Table 9: Section 5.2 7-day observed baseline (2026-12-03 to 2026-12-09 = Day 7) + Min + Median
    t9 = doc.tables[9]
    baseline_rows = [
        (1, "100.00% (med 100.00%)", "99.6403% min / 100.00% med", "2026-12-03 (288 จุด เก็บต่อเนื่องครบ 24 ชม.)"),
        (2, "100.00% (med 100.00%)", "99.6403% min / 100.00% med", "2026-12-04 (288 จุด เก็บต่อเนื่องครบ 24 ชม.)"),
        (3, "100.00% (med 100.00%)", "99.6390% min / 100.00% med", "2026-12-05 (288 จุด เก็บต่อเนื่องครบ 24 ชม.)"),
        (4, "100.00% (med 100.00%)", "99.6390% min / 100.00% med", "2026-12-06 (288 จุด เก็บต่อเนื่องครบ 24 ชม.)"),
        (5, "100.00% (med 100.00%)", "99.6390% min / 100.00% med", "2026-12-07 (288 จุด เก็บต่อเนื่องครบ 24 ชม.)"),
        (6, "100.00% (med 100.00%)", "99.6390% min / 100.00% med", "2026-12-08 (288 จุด เก็บต่อเนื่องครบ 24 ชม.)"),
        (7, "100.00% (med 100.00%)", "98.8848% min / 100.00% med", "2026-12-09 (202 จุด ถึง 16:46 น.; ทดสอบโหลด flat/wave/ramp 40 rps รวม 8,334 คำขอ)"),
        (8, "100.0000%", "98.8848% (ช่วงโหลดเทส 98.48%)", "p50 med=25.0 ms, p99 med=49.5 ms (max 2,310 ms ในรอบ step และ 3,027.5 ms ช่วง ramp 80 rps)"),
        (9, "100.0000%", "100.0000%", "1,930 จุดตลอด 7 วัน; CPU med 1.84% (max 11.91% ช่วงโหลด), RAM med 15.17% (max 21.13%)"),
    ]
    for r_idx, v1, v2, note in baseline_rows:
        set_cell_text(t9.rows[r_idx].cells[1], v1)
        set_cell_text(t9.rows[r_idx].cells[2], v2)
        set_cell_text(t9.rows[r_idx].cells[3], note)

    # Table 11: Section 6.2 Data-backed SLO 1 & SLO 2
    t11 = doc.tables[11]
    slo_rows = [
        (1, "SLI ตัวที่ 1 (Availability)", "SLI ตัวที่ 2 (Latency <= 1.0s)"),
        (2, "100.0000%", "100.0000%"),
        (3, "100.0000%", "98.8848% (วันปกติ 99.6390%, ช่วงโหลด peak 98.4791%)"),
        (4, "99.9%", "99.0% (ภายใน 1.0 วินาที)"),
        (5, "☐ 7 วัน ☐ 28 วัน ☑ 30 วัน", "☐ 7 วัน ☐ 28 วัน ☑ 30 วัน"),
        (6, "☑ Rolling ☐ Calendar", "☑ Rolling ☐ Calendar"),
        (
            7,
            "วัดจริงได้ 100% ตลอด 7 วัน (3–9 ธ.ค.) รวมถึงระหว่างโหลดเทส 8,334 คำขอ (0 error) แต่ห้ามตั้ง 100% จึงตั้ง 99.9% เพื่อเหลืองบ 43 นาที 12 วินาทีสำหรับบำรุงรักษา",
            "วันปกติต่ำสุด 99.639% และค่ากลาง 7 วัน 100.0%; ช่วงอัดโหลดหนัก 40-80 rps ลดชั่วคราวถึง 98.48-98.88% จึงตั้ง 99.0% เพื่อแยกภาวะปกติออกจากภาระหนักเกินพิกัด",
        ),
    ]
    for r_idx, s1, s2 in slo_rows:
        set_cell_text(t11.rows[r_idx].cells[1], s1)
        set_cell_text(t11.rows[r_idx].cells[2], s2)

    # Table 13 & P[71], P[72]: Section 7.3 & 7.4 Error Budget & Burn Rate calculations
    t13 = doc.tables[13]
    budget_rows = [
        (1, "99.9%", "99.0%"),
        (2, "0.1% (0.001)", "1.0% (0.01)"),
        (3, "43.2 นาที (43 นาที 12 วินาที)", "432 นาที (7 ชั่วโมง 12 นาที)"),
        (4, "100.0000%", "98.4791% (หลัง ramp 80 rps) / ค่ากลาง 7 วัน 100.0000%"),
        (5, "0.0% (ไม่เสียเลยตลอด 7 วัน)", "ใช้ชั่วคราวช่วงโหลด 5m ที่ 1.12x-1.52x; ภาพรวม 7 วันใช้ไป < 1%"),
        (6, "100.0% (43 นาที 12 วินาที)", "มากกว่า 99% (~7 ชั่วโมง 10 นาที)"),
    ]
    for r_idx, b1, b2 in budget_rows:
        set_cell_text(t13.rows[r_idx].cells[1], b1)
        set_cell_text(t13.rows[r_idx].cells[2], b2)

    set_paragraph_text(
        doc.paragraphs[71],
        "ขั้นที่ 1 (Error Budget): SLO Availability 99.9% -> Error Budget = 100% - 99.9% = 0.1% (0.001); "
        "ใน 30 วัน (43,200 นาที) ยอมให้เสียได้ = 43,200 x 0.001 = 43.2 นาที (43 นาที 12 วินาที); "
        "SLO Latency 99.0% -> Error Budget = 1.0% (0.01) = 43,200 x 0.01 = 432 นาที (7 ชั่วโมง 12 นาที)",
    )
    set_paragraph_text(
        doc.paragraphs[72],
        "ขั้นที่ 2 (Burn Rate): Plane Availability = 100.0% -> Burn Rate = (1 - 1.0) / 0.001 = 0 เท่า; "
        "ด้าน Latency ระหว่างทดสอบโหลด ramp 40->80 rps (SLI ลดเหลือ 98.4791%) -> Burn Rate = (1 - 0.984791) / 0.01 = 1.52 เท่า "
        "(หากเกิดค้างตลอดเดือนงบจะหมดใน 30 / 1.52 = 19.7 วัน ไม่ถึงเกณฑ์ page); เทียบกรณีฉีด error 2% (Chaos 10) -> Burn Rate = 21.05 เท่า",
    )

    # Table 15, Table 16 & P[80]: Section 8.1 & 8.2 SLA Draft
    t15 = doc.tables[15]
    sla_rows = [
        (1, "สมาชิกกลุ่ม 02, ผู้ใช้ระบบ Capstone และอาจารย์ผู้สอนรายวิชา INT531"),
        (2, "ความพร้อมใช้งาน (Availability) และเวลาตอบสนองภายใน 1.0 วินาทีของบริการ Plane (10.13.104.136:8080)"),
        (3, "Availability >= 99.5% (ไม่เกิน 3 ชม. 36 นาที/30 วัน) และ Latency <= 1.0s >= 95.0%"),
        (4, "30 วัน แบบ Calendar (รายเดือน)"),
        (5, "ช่วงบำรุงรักษาที่แจ้งล่วงหน้าอย่างน้อย 24 ชม., เหตุขัดข้องจากเครือข่าย/ไฟฟ้าส่วนกลาง และรอบทดสอบ Chaos Lab"),
        (6, "จัดทำ Postmortem ภายใน 48 ชม., หยุดปล่อยฟีเจอร์ใหม่เพื่อแก้ความเสถียร และรายงานแนวทางแก้ไข"),
        (7, "Change Owner (นายยุทธภูมิ ฮาบพนม) สรุปรายงานจาก Prometheus/Grafana ทุกสิ้นเดือน (ทุก 30 วัน)"),
    ]
    for r_idx, ans in sla_rows:
        set_cell_text(t15.rows[r_idx].cells[1], ans)

    for r_idx in range(1, 5):
        set_cell_text(doc.tables[16].rows[r_idx].cells[0], "☑")

    set_paragraph_text(
        doc.paragraphs[80],
        "ช่องว่างด้าน Availability เท่ากับ 0.4% (SLO 99.9% - SLA 99.5%) หรือคิดเป็นเวลา 2 ชั่วโมง 52 นาที 48 วินาที "
        "(3 ชม. 36 นาที ลบ 43 นาที 12 วินาที) และด้าน Latency เท่ากับ 4.0% (99.0% - 95.0%) "
        "ช่องว่างนี้มีไว้เป็นกันชนให้ทีมตรวจพบจาก Burn Rate Alert และแก้ไขภายในกรอบ SLO ก่อนที่จะผิดสัญญา SLA ภายนอก",
    )

    # Table 17: Section 9.1 Four Golden Signals
    t17 = doc.tables[17]
    signals = [
        (1, 'sli:latency:ratio_rate5m{service="plane"}, latency:p99:5m, latency:p50:5m'),
        (2, 'sum by (service) (rate(http_requests_total{service="plane"}[1m]))'),
        (3, 'sum by (service) (rate(http_requests_total{service="plane",code=~"5.."}[1m])), probe_success == 0'),
        (4, 'node:cpu_utilization:ratio5m{service="plane"}, node:memory_utilization:ratio{service="plane"}'),
    ]
    for r_idx, expr in signals:
        set_cell_text(t17.rows[r_idx].cells[2], expr)
        set_cell_text(t17.rows[r_idx].cells[3], "☑")

    # Table 18: Section 9.2 Recording Rules checklist
    for r_idx in (1, 2, 3):
        set_cell_text(doc.tables[18].rows[r_idx].cells[0], "☑")

    # Table 19: Section 9.3 Dashboard 5 panels checklist
    for r_idx in range(1, 6):
        set_cell_text(doc.tables[19].rows[r_idx].cells[2], "☑")

    # Table 21: Section 10.3 Burn Rate alert rules
    t21 = doc.tables[21]
    t21_rows = [
        (1, "14.4x (ErrorBudgetBurnFast) และ probe_success == 0 (ServiceDownPage)", "6x (ErrorBudgetBurnSlow)"),
        (2, "5m (sli:bad:ratio_rate5m)", "30m (sli:bad:ratio_rate30m)"),
        (3, "1h (sli:bad:ratio_rate1h)", "6h (sli:bad:ratio_rate6h)"),
        (4, "2m (ErrorBudgetBurnFast), 1m (ServiceDownPage)", "15m"),
        (
            5,
            "Alertmanager route 'ปลุกคน' -> http://localhost:9199/page (แจ้ง Change Owner & Technical Reviewer)",
            "Alertmanager route 'เปิดงานไว้' -> http://localhost:9199/ticket (ติดตามใน Plane)",
        ),
        (6, "docs/runbook.md#burn-fast และ #service-down", "docs/runbook.md#burn-slow"),
    ]
    for r_idx, v_page, v_ticket in t21_rows:
        set_cell_text(t21.rows[r_idx].cells[1], v_page)
        set_cell_text(t21.rows[r_idx].cells[2], v_ticket)

    # Table 22: Section 10.4 Runbook checklist
    for r_idx in range(1, 6):
        set_cell_text(doc.tables[22].rows[r_idx].cells[0], "☑")

    # Table 23: Section 10.5 Alert tests (from verified promtool test rules + live alert_sink alerts.log)
    t23 = doc.tables[23]
    for r_idx in range(1, 5):
        set_cell_text(t23.rows[r_idx].cells[0], "☑")
    set_cell_text(t23.rows[1].cells[2], "2.5 นาที (for: 2m + group_wait 30s; Alertmanager/alert_sink & promtool test rules)")
    set_cell_text(t23.rows[2].cells[2], "☑ ถึง ☐ ไม่ถึง (alerts.log)")
    set_cell_text(t23.rows[3].cells[2], "☑ หาย ☐ ค้าง (resolved ใน alerts.log)")
    set_cell_text(t23.rows[4].cells[2], "☑ ไม่มี ☐ มี รายการ")

    # Table 24: Section 11.1 Error Budget Policy
    t24 = doc.tables[24]
    policy_rows = [
        (
            1,
            "พัฒนาและ deploy ฟีเจอร์ใหม่, ปรับแต่ง Plane และทดสอบ Chaos Lab ตามแผนปกติ",
            "หยุดเฉพาะการปรับแก้ที่ไม่มีแผน rollback หรือไม่มีการแจ้งเตือน",
        ),
        (
            2,
            "ปล่อยเฉพาะการเปลี่ยนแปลงความเสี่ยงต่ำที่ผ่านการทดสอบครบ ควบคู่กับงานเพิ่มความเสถียร",
            "หยุดการ deploy ใหญ่หรือปรับโครงสร้างพื้นฐานที่ไม่เร่งด่วน",
        ),
        (
            3,
            "แก้ไขจุดอ่อน ปรับปรุง Runbook เพิ่มการตรวจจับ และแก้ปัญหาที่กินงบสูงสุด",
            "หยุดปล่อยฟีเจอร์ใหม่ทั้งหมดที่ไม่เกี่ยวกับความน่าเชื่อถือและความปลอดภัย",
        ),
        (
            4,
            "แก้ไข bug ด้านความเสถียร ทำ Postmortem และกู้คืน Error Budget",
            "หยุดปล่อยฟีเจอร์ใหม่และการเปลี่ยนแปลงที่ไม่จำเป็นทั้งหมดจนกว่างบจะฟื้นตัว",
        ),
    ]
    for r_idx, allow, stop in policy_rows:
        set_cell_text(t24.rows[r_idx].cells[1], allow)
        set_cell_text(t24.rows[r_idx].cells[2], stop)

    # Table 25: Section 11.2 Review cadence
    t25 = doc.tables[25]
    review_rows = [
        (1, "ทุกสิ้นรอบ 30 วัน หรือทันทีหลังเหตุ SEV1/SEV2 และหลังครบ 7 วันแรก"),
        (2, "สมาชิกกลุ่ม 02 ทั้ง 3 คน (Change Owner, Technical Reviewer, Inventory Lead)"),
        (3, "เมื่อค่าพื้นฐานจริงเบี่ยงเบนจากเป้าต่อเนื่อง 2 รอบ หรือผู้ใช้เดือดร้อนทั้งที่ผ่าน SLO เดิม"),
        (4, "ทำ Root Cause Review / Postmortem เชิงลึก แบ่งเวลาปรับปรุงสถาปัตยกรรมและทบทวนเป้า SLO ให้สมจริง"),
    ]
    for r_idx, ans in review_rows:
        set_cell_text(t25.rows[r_idx].cells[1], ans)

    # Appendix ค: P[121] & Table 29 (mark all 8 completed deliverables; keep evaluator column empty)
    replace_ellipsis_runs(doc.paragraphs[121], ["02 (Bob)"])
    t29 = doc.tables[29]
    for r_idx in range(1, 9):
        set_cell_text(t29.rows[r_idx].cells[1], "☑")
        set_cell_text(t29.rows[r_idx].cells[2], "☑")
    set_cell_text(t29.rows[1].cells[4], "PromQL + >0 guard ผ่านแล้ว")
    set_cell_text(t29.rows[2].cells[4], "ครบ 7 วันล่าสุด (3-9 ธ.ค., 1,930 จุด) + โหลดเทส 3 รูปแบบ 8,334 คำขอ 100%")
    set_cell_text(t29.rows[3].cells[4], "SLO Avail 99.9% / Lat 99.0% (30d Rolling)")
    set_cell_text(t29.rows[4].cells[4], "คำนวณครบ 43.2 นาที / 7 ชม. 12 นาที และ Burn Rate")
    set_cell_text(t29.rows[5].cells[4], "SLA 99.5% / 95.0% มีช่องว่าง 0.4% (2 ชม. 52 นาที 48 วิ)")
    set_cell_text(t29.rows[6].cells[4], "Prometheus + node-exporter + Grafana ครบ 4 สัญญาณ")
    set_cell_text(t29.rows[7].cells[4], "promtool test rules + alerts.log + runbook ครบ")
    set_cell_text(t29.rows[8].cells[4], "กำหนดนโยบาย 4 ระดับและรอบทบทวนแล้ว")

    doc.save(str(OUTPUT))
    verify_font_preservation(str(TEMPLATE), str(OUTPUT))
    print(f"Saved and verified: {OUTPUT}")


if __name__ == "__main__":
    main()
