#!/usr/bin/env python3
"""Fill INT531 Chaos Lab .docx template for Group 02 (Bob) while preserving fonts and sizes."""

from pathlib import Path
import docx


HERE = Path(__file__).resolve().parent
TEMPLATE = HERE / "template_chaos_lab.docx"
OUTPUT = HERE.parent / "INT531_Lab_ทดสอบสถานการณ์ปัญหา_SLO_Group02_Bob.docx"


def set_cell_text_preserve_style(cell, text: str) -> None:
    """Populate a table cell without overriding paragraph style or docDefaults font/size."""
    p = cell.paragraphs[0]
    if p.runs:
        p.runs[0].text = text
        for extra in p.runs[1:]:
            extra.text = ""
    else:
        p.add_run(text)


def main() -> None:
    doc = docx.Document(str(TEMPLATE))

    # Header paragraph P[5]: Group 02 (Bob) and members
    p_header = doc.paragraphs[5]
    for r in p_header.runs:
        if "…" in r.text and len(r.text) <= 15:
            r.text = "02 (Bob)"
        elif "…" in r.text:
            r.text = (
                "นายภัคพล ธีรชัยศุภกิจ, นายยุทธภูมิ ฮาบพนม, นายศุภฤกษ์ กมลเนตร "
                "(ผู้บันทึก: นายยุทธภูมิ ฮาบพนม)"
            )

    # Table 4: Section 5.2 Manual fault injection (error_rate=0.2)
    t4 = doc.tables[4]
    t4_rows = [
        ("100.0000%", "0.0%", "0.00x", "OK อยู่ในเกณฑ์"),
        ("94.6463%", "5353.7%", "53.54x", "PAGE เผาเร็วมาก ต้องเรียกคนทันที"),
        ("88.5281%", "11471.9%", "114.72x", "PAGE เผาเร็วมาก ต้องเรียกคนทันที"),
        ("90.6112%", "9388.8%", "93.89x", "PAGE เผาเร็วมาก ต้องเรียกคนทันที"),
        ("95.0351%", "4964.9%", "49.65x", "PAGE เผาเร็วมาก ต้องเรียกคนทันที"),
    ]
    for idx, vals in enumerate(t4_rows, start=1):
        for col, val in enumerate(vals, start=1):
            set_cell_text_preserve_style(t4.rows[idx].cells[col], val)

    # Table 5: Section 5.3 Questions
    t5 = doc.tables[5]
    t5_answers = [
        (
            "ตามสูตร (0.20 / 0.001) Burn Rate จะอยู่ที่ 200 เท่า สำหรับ SLO 99.9%; "
            "ในการทดลองจริงบน slo_watch หลังฉีด 30 วินาทีขึ้นเป็น 114.72 เท่า "
            "เนื่องจากหน้าต่างคำนวณยังรวมคำขอปกติก่อนฉีด 318 คำขออยู่ด้วย"
        ),
        (
            "ไม่กลับคืนมา แม้ล้างความผิดปกติแล้ว Error Budget ที่เสียไปยังคงอยู่ในหน้าต่าง "
            "(หลังล้าง 10 วินาทีอยู่ที่ 9388.8% และ 60 วินาทีลดลงเหลือ 4964.9% "
            "เพราะสัดส่วนคำขอปกติใหม่เข้ามาหารเฉลี่ย แต่คำขอที่ล้มเหลวไปแล้วไม่หายไป)"
        ),
        (
            "Burn Rate จะลดลง 10 เท่าจาก 200 เท่าเหลือ 20 เท่า "
            "เพราะ Error Budget เพิ่มจาก 0.1% (0.001) เป็น 1% (0.01) จึงคำนวณได้ 0.20 / 0.01 = 20 เท่า"
        ),
    ]
    for idx, ans in enumerate(t5_answers, start=1):
        set_cell_text_preserve_style(t5.rows[idx].cells[2], ans)

    # Table 7: Scenario 01 latency creep
    t7 = doc.tables[7]
    set_cell_text_preserve_style(t7.rows[1].cells[1], "100.0000% (ไม่ลดลงเลยตลอดสถานการณ์)")
    set_cell_text_preserve_style(t7.rows[2].cells[1], "72.9329%")
    set_cell_text_preserve_style(
        t7.rows[3].cells[1],
        "ระยะที่ 3 (เริ่มต่ำกว่า SLO 99.0% ที่ t=31.5s เหลือ 95.8668% เมื่อหน่วง 1800 ms)",
    )

    # Table 8: Scenario 02 error spike
    t8 = doc.tables[8]
    set_cell_text_preserve_style(t8.rows[1].cells[1], "107.09x")
    set_cell_text_preserve_style(
        t8.rows[2].cells[1],
        "7930.0% ของงบช่วงตัวอย่าง (Availability คงเหลือ 92.0700% เมื่อจบ)",
    )
    set_cell_text_preserve_style(
        t8.rows[3].cells[1],
        "กฎ Prometheus (for: 2m) ไม่ดังเพราะเหตุการณ์ 90 วินาทีสั้นกว่า 2 นาที "
        "(slo_watch แสดงสถานะ PAGE หลังฉีด ~3 วินาทีที่ t=12.7s ณ SPEED=8) "
        "ไม่ควรปลุกคนเพื่อลด alert fatigue แต่ต้องเก็บข้อมูลใช้งบย้อนหลัง",
    )

    # Table 9: Scenario 03 dependency outage
    t9 = doc.tables[9]
    set_cell_text_preserve_style(
        t9.rows[1].cells[1],
        "นับ HTTP 502 จากบริการชั้นล่างเป็นความผิดพลาดใน SLI ของบริการเรา",
    )
    set_cell_text_preserve_style(
        t9.rows[2].cells[1],
        "SLI ต้องสะท้อนประสบการณ์จริงของผู้ใช้ ผู้ใช้ไม่สามารถใช้งานได้เมื่อเจอ 502 "
        "ไม่ว่าสาเหตุจะมาจากชั้นล่างหรือโค้ดของเราเอง",
    )
    set_cell_text_preserve_style(
        t9.rows[3].cells[1],
        "แยกบันทึก Error Budget Attribution และติดตาม metric app_dependency_up "
        "ใน Postmortem เพื่อใช้ทบทวน SLA กับผู้ให้บริการชั้นล่างแทนการลงโทษทีม",
    )

    # Table 10: Scenario 04 memory leak
    t10 = doc.tables[10]
    set_cell_text_preserve_style(
        t10.rows[1].cells[1],
        "19:12:39 UTC (02:12:39 น.) — app_memory_leaked_bytes พุ่งจาก 0 เป็น 440.4 MB",
    )
    set_cell_text_preserve_style(
        t10.rows[2].cells[1],
        "19:12:57 UTC (02:12:57 น.) — app_queue_depth เริ่มขึ้นเป็น 20 และ avg latency "
        "ขยับจาก 43.8 ms เป็น 72.8 ms (SLI 1s ยังอยู่ที่ 100%)",
    )
    set_cell_text_preserve_style(
        t10.rows[3].cells[1],
        "18 วินาทีที่ SPEED=8 (เทียบเท่า ~144 วินาที หรือ ~2.4 นาทีในเวลาจริง 1x)",
    )

    # Table 11: Scenario 05 & 06 CPU saturation & queue backlog
    t11 = doc.tables[11]
    set_cell_text_preserve_style(t11.rows[1].cells[1], "49.0 ms (ปกติ 43.3 ms)")
    set_cell_text_preserve_style(
        t11.rows[1].cells[2],
        "56.4 ms (และในสถานการณ์ 06 ที่คิว 1,473 พุ่งถึง 286.7 ms)",
    )
    set_cell_text_preserve_style(t11.rows[2].cells[1], "1.13 เท่า")
    set_cell_text_preserve_style(
        t11.rows[2].cells[2],
        "1.30 เท่า (บน 4 vCPU; ในสถานการณ์ 06 คิวสะสมพุ่งเป็น 6.46 เท่า)",
    )

    # Table 12 & 13: Scenario 07 bad deploy & rollback
    t12 = doc.tables[12]
    set_cell_text_preserve_style(t12.rows[1].cells[1], "02:16:11 น. (19:16:11 UTC)")
    set_cell_text_preserve_style(t12.rows[2].cells[1], "02:16:18 น. (19:16:18 UTC — สถานะ PAGE บน slo_watch)")
    set_cell_text_preserve_style(t12.rows[3].cells[1], "02:16:26 น. (19:16:26 UTC — rollback สำเร็จ)")

    t13 = doc.tables[13]
    set_cell_text_preserve_style(t13.rows[1].cells[2], "7 วินาที (SPEED=8, เทียบเท่า ~56 วินาทีเวลาจริง)")
    set_cell_text_preserve_style(
        t13.rows[2].cells[2],
        "15 วินาที (SPEED=8, เทียบเท่า ~120 วินาทีเวลาจริง; ระดับ Elite < 1 ชม. ตาม DORA)",
    )
    set_cell_text_preserve_style(
        t13.rows[3].cells[2],
        "Availability ต่ำสุด 95.7474% (4252.6% ของงบช่วงตัวอย่าง; Burn Rate สูงสุด 42.53x)",
    )

    # Table 14: Scenario 08 slow burn
    t14 = doc.tables[14]
    set_cell_text_preserve_style(t14.rows[1].cells[1], "3.77x – 17.11x (คงตัวช่วง 14.7x–17.1x)")
    set_cell_text_preserve_style(
        t14.rows[2].cells[1],
        "1633.8% ของงบช่วงตัวอย่าง (Availability ลดเหลือ 98.3662%)",
    )
    set_cell_text_preserve_style(
        t14.rows[3].cells[1],
        "บน slo_watch ขึ้น WATCH -> TICKET -> PAGE; ใน Prometheus กฎ ErrorBudgetBurnSlow (ticket, 6x) "
        "ออกแบบมาเพื่อจับเหตุเผาช้าลักษณะนี้",
    )

    # Table 15: Scenario 10 mixed diagnosis (actual observed run with SPEED=4)
    t15 = doc.tables[15]
    set_cell_text_preserve_style(
        t15.rows[1].cells[1],
        "~60 วินาที (พบ app_memory_leaked_bytes โต 12 MB/s ตั้งแต่วินาทีที่ 15 และ Availability ลดเหลือ 97.8954%, Burn Rate 21.05x)",
    )
    set_cell_text_preserve_style(
        t15.rows[2].cells[1],
        "หน่วยความจำรั่วต่อเนื่อง (memory_leak_mb_s=12) ร่วมกับ HTTP 500 error (2%) โดย latency ปกติ (avg 42.7 ms)",
    )
    set_cell_text_preserve_style(
        t15.rows[3].cells[1],
        "error_rate=0.02, error_code=500, memory_leak_mb_s=12.0 (รั่วสะสม ~918 MB ใน 77 วินาที ณ SPEED=4)",
    )
    set_cell_text_preserve_style(
        t15.rows[4].cells[1],
        "ถูกต้อง — เมตริก saturation (memory_leaked_bytes) เตือนก่อนที่ latency จะตก และ Burn Rate 21.05x ยืนยัน 2% error",
    )

    # Table 21: Deliverables checklist (all 8 items checked)
    t21 = doc.tables[21]
    for r_idx in range(1, 9):
        set_cell_text_preserve_style(t21.rows[r_idx].cells[0], "☑")

    # Appendix ค: P[136], P[137], Table 25
    p136 = doc.paragraphs[136]
    for r in p136.runs:
        if r.text == "…………":
            r.text = "02 (Bob)"
        elif "☐ small" in r.text:
            r.text = "☐ small ☐ medium ☑ large"

    p137 = doc.paragraphs[137]
    for r in p137.runs:
        if "☐ บริการเดโม" in r.text:
            r.text = (
                "☐ บริการเดโม ☑ แอปของกลุ่มเอง ชื่อ Plane (10.13.104.136:8080) "
                "+ ชุดทดสอบ Chaos (:18080)"
            )

    t25 = doc.tables[25]
    for r_idx in range(1, 10):
        set_cell_text_preserve_style(t25.rows[r_idx].cells[1], "☑")
        set_cell_text_preserve_style(t25.rows[r_idx].cells[2], "☑")
        set_cell_text_preserve_style(t25.rows[r_idx].cells[3], "☑")
    set_cell_text_preserve_style(t25.rows[1].cells[4], "latency ต่ำสุด 72.93%, avail 100%")
    set_cell_text_preserve_style(t25.rows[2].cells[4], "peak 107.09x, short spike < for:2m")
    set_cell_text_preserve_style(t25.rows[3].cells[4], "นับ 502 เป็น SLI และแยก attribution")
    set_cell_text_preserve_style(t25.rows[4].cells[4], "leak 440.4 MB, queue นำหน้า 18s (SPEED=8)")
    set_cell_text_preserve_style(t25.rows[5].cells[4], "CPU 60%: 1.13x, CPU 95%: 1.30x (4 vCPU)")
    set_cell_text_preserve_style(t25.rows[6].cells[4], "queue 1,473 -> avg 286.7 ms (6.46x)")
    set_cell_text_preserve_style(t25.rows[7].cells[4], "MTTD 7s, MTTR 15s (SPEED=8)")
    set_cell_text_preserve_style(t25.rows[8].cells[4], "3% error -> Burn Rate 3.77x-17.11x")
    set_cell_text_preserve_style(t25.rows[9].cells[4], "error 2% + leak 12 MB/s -> Burn Rate 21.05x")

    doc.save(str(OUTPUT))
    print(f"Saved: {OUTPUT}")


if __name__ == "__main__":
    main()
