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

    # Table 6: Daily check log (Day 1 recorded today; Days 2-7 left for daily checks)
    t6 = doc.tables[6]
    set_cell_text(t6.rows[1].cells[1], "2026-11-25")
    set_cell_text(t6.rows[1].cells[2], "02:53 น.")
    set_cell_text(t6.rows[1].cells[3], "1")
    set_cell_text(
        t6.rows[1].cells[4],
        "เตือนเฉพาะไม่มี app_uptime_seconds (โหมด byo) และเพิ่งเริ่มเก็บ < 7 วัน; ทราฟฟิก 1.00 req/s, scrape 100%",
    )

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
        9: "2026-11-25 01:47 น. (+07:00) / 2026-11-24 18:47 UTC",
        10: "2026-12-02 01:47 น. (+07:00)",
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
