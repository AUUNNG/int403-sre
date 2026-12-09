#!/usr/bin/env python3
"""Fill INT531 Day 0 Readiness .docx template for Group 02 (Bob) preserving original fonts/sizes."""

from pathlib import Path
import docx
from docx_helpers import replace_ellipsis_runs, set_cell_text, verify_font_preservation


HERE = Path(__file__).resolve().parent
TEMPLATE = HERE / "template_readiness.docx"
OUTPUT = HERE.parent / "INT531_ใบเตรียมก่อนเริ่ม_สัปดาห์SLO_Group02_Bob.docx"


def main() -> None:
    doc = docx.Document(str(TEMPLATE))

    # P[4]: กลุ่มที่ ………… ผู้รับผิดชอบงานนี้ ………………………………………
    replace_ellipsis_runs(
        doc.paragraphs[4],
        [
            "02 (Bob)",
            "นายยุทธภูมิ ฮาบพนม (พร้อมสมาชิก นายภัคพล ธีรชัยศุภกิจ, นายศุภฤกษ์ กมลเนตร)",
        ],
    )

    # Table 0: Two tasks to finish today
    for r_idx in (1, 2):
        set_cell_text(doc.tables[0].rows[r_idx].cells[0], "☑")

    # Table 2: App qualification checklist (Plane satisfies all 4)
    for r_idx in range(1, 5):
        set_cell_text(doc.tables[2].rows[r_idx].cells[0], "☑")

    # Table 6: Daily check log (7-day window 2026-12-03 = Day 1 through 2026-12-09 = Day 7)
    t6 = doc.tables[6]
    daily_rows = [
        (1, "2026-12-03", "09:00 น.", "1", "timer รัน (02:00 UTC); ครบ 168 ชม. scrape 100% (โหมด byo ไม่มี app_uptime_seconds)"),
        (2, "2026-12-04", "09:00 น.", "1", "timer รัน (02:00 UTC); ครบ 168 ชม. scrape 100%, 288 จุด/วัน (100% avail)"),
        (3, "2026-12-05", "09:00 น.", "1", "timer รัน (02:00 UTC); ครบ 168 ชม. scrape 100%, 288 จุด/วัน (100% avail)"),
        (4, "2026-12-06", "09:00 น.", "1", "timer รัน (02:00 UTC); ครบ 168 ชม. scrape 100%, 288 จุด/วัน (100% avail)"),
        (5, "2026-12-07", "09:00 น.", "1", "timer รัน (02:00 UTC); ครบ 168 ชม. scrape 100%, 288 จุด/วัน (100% avail)"),
        (6, "2026-12-08", "09:00 น.", "1", "timer รัน (02:00 UTC); ครบ 168 ชม. scrape 100%, 288 จุด/วัน (100% avail)"),
        (7, "2026-12-09", "09:00 น.", "1", "timer รัน (02:00 UTC) 100% scrape; ทดสอบโหลด flat/wave/ramp 40 rps รวม 8,334 คำขอสำเร็จ 100%"),
    ]
    for day_idx, dt, tm, code, note in daily_rows:
        set_cell_text(t6.rows[day_idx].cells[1], dt)
        set_cell_text(t6.rows[day_idx].cells[2], tm)
        set_cell_text(t6.rows[day_idx].cells[3], code)
        set_cell_text(t6.rows[day_idx].cells[4], note)

    # Table 7: Section 6 report table for instructor
    t7 = doc.tables[7]
    answers = {
        1: "02 (Bob)",
        2: "☑ แอปของกลุ่มเอง ☐ บริการเดโม",
        3: "Plane (Self-hosted Project Management)",
        4: "☐ Integrated Project ☐ Capstone ☑ อื่น ระบบบริหารจัดการงานของกลุ่มบน VM",
        5: "เว็บและ API สำหรับบริหารจัดการโปรเจกต์ Issue และงานของทีม (Makeplane v1.5.0)",
        6: "VM grp02-ubuntu-01 (groot) IP 10.13.104.136 พอร์ต 8080 (probe metrics พอร์ต 9105)",
        7: "plane",
        8: "☐ demo ☑ byo",
        9: "2026-11-25 01:47 น. (+07:00) (รอบประเมิน 7 วัน: 2026-12-03 ถึง 2026-12-09)",
        10: "2026-12-09 (นับวันนี้เป็นวันที่ 7 จากหน้าต่าง 2026-12-03 ถึง 2026-12-09)",
        11: "☑ ใช่ (Prometheus :9090, Alertmanager :9093, Grafana :3000) ☐ ไม่ ใช้ slo_watch แทน",
        12: "นายยุทธภูมิ ฮาบพนม (พร้อม int531-check-collecting.timer ตรวจอัตโนมัติ 09:00 น. ทุกวัน)",
    }
    for row_idx, val in answers.items():
        set_cell_text(t7.rows[row_idx].cells[1], val)

    # Table 9: Section 8 ordered steps (R7 left unchecked until user sends Table 6 to instructor)
    for r_idx in (1, 2, 3, 4, 5, 6, 8):
        set_cell_text(doc.tables[9].rows[r_idx].cells[0], "☑")

    doc.save(str(OUTPUT))
    verify_font_preservation(str(TEMPLATE), str(OUTPUT))
    print(f"Saved and verified: {OUTPUT}")


if __name__ == "__main__":
    main()
