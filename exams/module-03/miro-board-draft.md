# ผังบอร์ด Miro ฉบับสอบปลายภาค INT531 (10 บทตรงตามตารางอาจารย์)

## ข้อกำหนดการจัดวางและสี (Canvas Layout & Visual Spec)

- **โครงสร้างหลัก:** Single View Canvas 1 หน้าจบ แนวนอนซ้ายไปขวา **10 Frames (ตรงตามตาราง 10 หัวข้อของอาจารย์)**
- **ระยะห่างระหว่าง Frame:** `160px` | **ขนาดต่อ Frame:** `1280 x 960 px` (2x2 Grid, ห่าง `32px`)
- **ระบบสี (Minimal & Systematic):**
  - กล่อง 1 (`#f0f5fd` / `#659df2` น้ำเงิน): **Part A: พูดด้วยคำตัวเอง (LO ขั้นผ่าน)**
  - กล่อง 2 (`#f7f7f7` / `#b0b0b0` เทา): **Part B: ตัวเลขและข้อดี-ข้อเสีย (Trade-off)**
  - กล่อง 3 (`#eaf9ef` / `#2dc75c` เขียว): **30s Evidence (ข้อ ข) & ถ้าทำใหม่จะเปลี่ยนอะไร**
  - กล่อง 4 (`#fff0f0` / `#bd0a0a` แดง): **กับดักที่ทำให้ตก A หรือโดนหัก B** (**สีแดงเฉพาะกล่องนี้**)

---

## Frame 1: Alerting, On-call และ Monitoring Strategy

### 1. Part A: พูดด้วยคำตัวเอง (LO ขั้นผ่าน)
- Symptom-based: ปลุกเฉพาะตอนผู้ใช้เจอปัญหาจริง (เว็บพัง/ช้า) ไม่ปลุกตอน CPU แค่ขึ้น
- Page vs Ticket: Page = ด่วนตื่นมาแก้ใน 5-15m | Ticket = รอแก้งานในเวลางาน 24-72h
- Precision (>=90% ดังจริงกี่ %) vs Recall (>=80% พังแล้วจับได้กี่ % พลาดคือพังเงียบ)
- Runbook: คู่มือให้คนเพิ่งตื่นตอนตี 2 (แม้ไม่ได้เขียนระบบ) ทำตามได้เลย

### 2. Part B: ตัวเลขและข้อดี-ข้อเสีย (Trade-off)
- Multi-window: `14.4x` (`1h`+`5m` -> หมด 2 วัน) = Page | `6x` (`6h`+`30m` -> 5 วัน) = Ticket
- Alertmanager: Inhibit (ใหญ่กลบย่อย) -> Silence (มีวันหมด) -> Group -> Route
- แยก VM Monitoring ออกนอกเครื่องแอป (ไม่งั้นแอปตาย ตัวเตือนตายตาม)
- Hygiene: `<= 2 Pages/กะ`, ทบทวน Top 5 Offenders ทุก 30 วัน

### 3. 30s Evidence (ข้อ ข) & ถ้าทำใหม่จะเปลี่ยนอะไร
- 30s: `slo.alerts.yml` / `alertmanager.yml` / `alerts.log` / `docs/runbook.md`
- หลักฐานจริง: ทดสอบ `promtool test rules` ผ่าน 3 กรณี และยิง Alert จริงลง `alerts.log`
- ถ้าทำใหม่: ตั้ง Alert `node_down` + `CMM Critical` ตั้งแต่วันแรก ลดช่องว่าง 32 ชม.
- ถ้าทำใหม่: แยก Monitoring นอก `groot` และตั้ง Single Central SNMP Poller

### 4. กับดักที่ทำให้ตก A หรือโดนหัก B [RED]
- ท่องคำว่า "Golden Rule" แต่อธิบายไม่ได้ว่าทำไม CPU 85% ถึงไม่ปลุก
- ลืมอธิบายหน้าที่ของ **Runbook** (ขาด 1 ใน 4 ประเด็นบังคับของส่วน A)
- กด Silence ถาวรไม่ใส่วันหมดอายุ -> พังเงียบ (False Negative)
- โดนปลุกเกิน 2 ครั้ง/กะแล้วแก้ด้วยการจ้าง Support เพิ่ม -> ต้อง Feature Freeze

---

## Frame 2: Toil, Automation, IaC

### 1. Part A: พูดด้วยคำตัวเอง (LO ขั้นผ่าน)
- Toil: งานทำมือ ซ้ำซาก เขียนโปรแกรมแทนได้ แก้เฉพาะหน้า ไร้ค่าถาวร โตตามบริการเป็นเส้นตรง
- เพดาน 50%: คุม Toil ไม่เกินครึ่ง เพื่อเหลือเวลากว่า 50% ทำวิศวกรรมแก้ต้นตอ
- Declarative: เขียนบอกปลายทางที่อยากได้ (ไม่ต้องสั่งทีละขั้น) | Idempotency: รันซ้ำได้ผลเดิม (`changed=0`)
- Drift: ของจริงบนเครื่องเพี้ยนจากโค้ด (เช่น แอบกดแก้ RAM ใน Proxmox UI)

### 2. Part B: ตัวเลขและข้อดี-ข้อเสีย (Trade-off)
- ROI 20 กลุ่ม: ทำมือ (`15m x 20 x 4 = 20h/ปี`) vs IaC (`12+4 = 16h` คุ้มทุนปีแรก)
- Automation Paradox: ทำผิดแล้วพังพร้อมกันทั้งระบบ -> ต้องมี 5 Safeguards (Dry run, Canary, Limit)
- Mutable (แก้ทับจนเครื่องเพี้ยน) vs Immutable (สร้างใหม่สลับ แต่ต้องแยก DB ออก)
- ห้าม Commit `.tfstate` ลง Git (Seven Sins: 1,326 secrets ค้างเฉลี่ย 98 เดือน)

### 3. 30s Evidence (ข้อ ข) & ถ้าทำใหม่จะเปลี่ยนอะไร
- 30s: `forms/day05/5_Bob_...30_Oct_2026.md` เทียบกับ `week15/demo-opentofu-ansible/Makefile`
- ถ้าทำใหม่: ย้ายการลง VM `groot` + Docker + Monitoring จากทำมือ Day 5 มาเป็นโค้ด IaC
- ถ้าทำใหม่: รันผ่าน CI/CD (`Commit -> Plan -> PR Review -> Apply -> Verify` ตาม A.8.32)
- เก็บ State บน Remote Backend Locking + เก็บ Secrets ใน Vault/OpenBao

### 4. กับดักที่ทำให้ตก A หรือโดนหัก B [RED]
- อธิบาย Toil แค่ว่า "งานน่าเบื่อ" แต่ขาดลักษณะโตเป็นเส้นตรงและไร้คุณค่าระยะยาว
- ลืมอธิบาย **Drift** หรือ **Idempotency** คำใดคำหนึ่ง
- รัน `tofu apply` จากโน้ตบุ๊กส่วนตัว / Commit `.tfstate` ขึ้น Git
- ไฟดับ 10 นาทีไม่ Shutdown เพราะ UPS อยู่ 15-20m -> แอร์ดับ ร้อน 40-50C ใน 3-5m

---

## Frame 3: Capacity Planning, Performance, Load Testing

### 1. Part A: พูดด้วยคำตัวเอง (LO ขั้นผ่าน)
- Demand/Supply: Demand คิดจากช่วงพีค (3-5x ค่าเฉลี่ย) เทียบ Supply สูงสุดที่ยังผ่าน SLO
- Headroom & N+1: เหลือพื้นที่ว่าง ~20% (เกิน 80% คิวล้นเว็บช้าชัน) + เผื่อเครื่องพัง 1 ตัว
- ชนิด Load Test: Load (โหลดจริง 20-60m), Stress (อัดหาจุดพัง), Soak (แช่นาน 4-24h), Spike (< 1m)
- หลัก USE (ตรวจฮาร์ดแวร์): **Utilization** (ใช้กี่ %), **Saturation** (คิวรอแน่นไหม), **Errors** (พังระดับ OS/HW)

### 2. Part B: ตัวเลขและข้อดี-ข้อเสีย (Trade-off)
- `Avg RPS = (Users x Req)/(Hours x 3,600)` | `Peak = Avg x (3-5x)`
- `Safe = Breaking x 0.80` | `Usable = Safe x ((N-1)/N)` (`N=2` พัง 1 โหลดพุ่ง 2x!)
- Closed Model (VU หยุดรอเว็บช้าเลยหลอกตา) vs Open Model (ยิงตาม Arrival Rate จริง)
- Autoscaling กัน Spike ไม่ทัน -> Reject เร็ว (`429/503` ใน 5ms) รักษา Goodput ไม่ให้ร่วงเป็น 0

### 3. 30s Evidence (ข้อ ข) & ถ้าทำใหม่จะเปลี่ยนอะไร
- 30s: `plane_loadtest_20261209_metrics.json` + `ramp40.log` + `wave40.log` (รวม 8,334 คำขอ)
- ผลจริง Plane: `ramp 8->80 rps` Avail 100% แต่ `p99` พุ่ง `49.5 -> 3,027.5 ms` (CPU แค่ `11.91%`)
- ถ้าทำใหม่: เพิ่ม **Soak Test (4-24h)** และ **Spike Test (< 1m)** + ตั้ง Rate Limit หน้า Proxy
- ถ้าทำใหม่: แยกเครื่อง Prometheus ออกจาก `groot` ไม่ให้ TSDB แย่งทรัพยากรตอนยิงโหลด

### 4. กับดักที่ทำให้ตก A หรือโดนหัก B [RED]
- ลืมพูดเรื่อง **ตัวชี้วัดตามหลัก USE (Utilization, Saturation, Errors)**
- ใช้ Closed Model / ยิง `/healthz` / ลืม Think Time 1-5s -> ผลเทสสวยหลอกตา
- รับโหลด 120% เข้ามาหมดกลัวผู้ใช้เจอ Error -> ดึง 100% แรกพังไปด้วยจน Goodput=0
- ยิง Load Test โดยไม่มีเอกสารอนุญาตเป็นลายลักษณ์อักษร (เสี่ยงผิด พ.ร.บ. คอมพิวเตอร์)

---

## Frame 4: Incident Management

### 1. Part A: พูดด้วยคำตัวเอง (LO ขั้นผ่าน)
- วงจร Incident: Detect -> Triage (ประเมิน/ตั้งทีม) -> Mitigate (กู้เร็วสุด) -> Resolve (เช็ก Metrics) -> Learn
- บทบาท ICS: **IC** (คุมภาพรวม ห้ามจับคีย์บอร์ด!), **OL** (พิมพ์คำสั่งคนเดียว), **CL** (สื่อสารนอก), **Scribe** (จดเวลาจริง)
- Severity: วัดจากหนักแค่ไหน x กระทบคนกี่คน (SEV1 ล่มหมด อัปเดต 30m | SEV2 กระทบหลัก 1h)
- บรรเทาก่อนหาสาเหตุ: กู้กลับมาใน 10m โดยยังไม่รู้สาเหตุ ดีกว่าปล่อยล่ม 2 ชม. เพื่อหา Root Cause

### 2. Part B: ตัวเลขและข้อดี-ข้อเสีย (Trade-off)
- ลังเลให้ประกาศ: เสียเวลาบุคลากรแค่ 10m (ลดระดับทีหลังได้) ดีกว่าไม่ประกาศจนพังยาว
- Human Factors: Overload, Tunnel Vision, **Time Dilation** (นึกว่าผ่าน 5m จริง 40m), Fatigue
- เกิน 15 นาทีไม่ดีขึ้นให้ Escalate | Mitigate 5 ขั้น: Rollback -> Flag -> Failover -> Drain -> Scale
- Shift Handover: ผู้รับทวนกลับครบ 4 ข้อ (Status, Actions Taken, In-flight, Unknowns)

### 3. 30s Evidence (ข้อ ข) & ถ้าทำใหม่จะเปลี่ยนอะไร
- 30s: `forms/post-mortem/incident-record-2026-11-21.md` + `docs/runbook.md`
- ผลจริง `INC-2026-1121-01` (`SEV2`): แยก VPN vs `.202` ได้ใน `12m` (`20:10 -> 20:22`) ด้วย `coreUTP_SW`
- ถ้าทำใหม่: ส่ง Status Update เป็นรอบทุก `1 ชม.` ตามเกณฑ์ SEV2 อย่างเป็นระบบ
- ถ้าทำใหม่: เตรียม Jump Host / OOB ที่เข้าเองได้ ไม่ต้องหวังพึ่งโชคเครื่อง `.206`

### 4. กับดักที่ทำให้ตก A หรือโดนหัก B [RED]
- สนับสนุนให้ IC ช่วยพิมพ์คำสั่งจะได้เร็วขึ้น -> ไม่มีคนคุมภาพรวมและแก้ Tunnel Vision
- ปิด Incident ด้วยความรู้สึก ("น่าจะหายแล้ว") -> ต้องยืนยันด้วย Metrics กลับสู่ปกติ
- ขอต่อเวลาอยู่ห้อง DC หลัง `16:00 น.` เป็น Escalation -> กฎ ISO A.7.4 ให้ทำ Handover
- สับสน Alert / Incident / Problem (10 Alerts อาจเป็น 1 Incident; Incident ซ้ำซาก = 1 Problem)

---

## Frame 5: Blameless Postmortem

### 1. Part A: พูดด้วยคำตัวเอง (LO ขั้นผ่าน)
- หลัก Blameless: เชื่อว่าคนทำดีสุดตามข้อมูลที่มีตอนนั้น ถาม *"ระบบยอมให้พลาดได้ไง"* แทน *"ใครผิด"*
- Contributing Factors: ระบบใหญ่ไม่ได้ล่มจากสาเหตุเดียว แต่เกิดจากช่องโหว่หลายชั้นมาชนกัน
- Action Item แบบ **SMART**: Specific (เจาะจง), Measurable (ตรวจวัดได้), Assignable (มีเจ้าของ), Relevant (แก้ระบบจริง), Time-bound (มีวันเสร็จ)

### 2. Part B: ตัวเลขและข้อดี-ข้อเสีย (Trade-off)
- `Detection Gap = Situational Awareness - Ground Truth` | แยก `TTD / TTM / TTR`
- จัดลำดับ 2x2 Impact/Effort: High Impact/Low Effort (Quick Win) ทำทันที
- Triggers: กระทบ SLA / เผางบ `> 20-50%` / แก้มือ / Detection Lag / Near Miss
- ห้ามเปิดชื่อคนผิดในรายงานสาธารณะ; Data Breach (PDPA) แจ้งเร็วสำคัญกว่ารอครบ 100%

### 3. 30s Evidence (ข้อ ข) & ถ้าทำใหม่จะเปลี่ยนอะไร
- 30s: `forms/post-mortem/postmortem-2026-11-21.md` (Summary 3 ประโยค + Timeline + ปัจจัยร่วม)
- ตัวเลขจริง: ล่ม `58h 49m` (`3,529m`), Gap `~1,947m (~32h)`, ปัจจัยร่วม 3 ข้อ, Lucky `.206`
- Action Items จริง: กำหนดเสร็จ `2026-11-29` มีเจ้าของและวิธีตรวจครบทั้ง 3 ข้อ
- ถ้าทำใหม่: แยกทำ Quick Win (ตั้ง Alert `node_down`/CMM) จบใน 48 ชม. + SOP แจ้งเปลี่ยน Disk

### 4. กับดักที่ทำให้ตก A หรือโดนหัก B [RED]
- ลงสาเหตุว่า "Human Error" หรือออก Action Item ว่า "ให้ระมัดระวังมากขึ้น" -> สอบตกทันที
- Hindsight Bias / Counterfactual ("รู้งี้/ถ้าไม่ถอดก็ไม่พัง") -> ไม่ช่วยแก้ระบบ
- หยุดที่ปัจจัยเดียว (Premature Closure) -> มองข้าม `DIMM 21` + ไม่มี Alert
- ลืมระบุ **Action Item แบบ SMART** และไม่รู้จัก Where We Got Lucky

---

## Frame 6: ติดตั้ง Server Proxmox และ Data Center ตาม ISO

### 1. Part A: พูดด้วยคำตัวเอง (LO ขั้นผ่าน)
- Change Management (`A.8.32`): ก่อนแตะเครื่องต้องขอ `CR`, ประเมินเสี่ยง, มีแผนถอย (`ROLL-01`+PONR), มีผู้อนุมัติ
- ทะเบียนครุภัณฑ์ (`INV-01` / `A.5.9`): จดรุ่น S/N เลขครุภัณฑ์ ตำแหน่ง U เพื่อคุมของหายและเบิกอะไหล่ตรงรุ่น
- Containment: กักแยกทางลมเย็นหน้าตู้-ลมร้อนหลังตู้ (วางของหนักล่างสุด `U1-U10`, ใส่ Blanking Panel, สายไฟ/สัญญาณคนละฝั่ง, Dual PSU)
- ขั้นตอนติดตั้ง Proxmox: จัดสาย/CMM -> บูต USB Installer -> ตั้ง Static IP (`.202`) -> ทดสอบ Reboot เช็ก BIOS `F1` -> เข้า `:8006`

### 2. Part B: ตัวเลขและข้อดี-ข้อเสีย (Trade-off)
- `Rack-01` (`42U`, `428.3/1,000 kg`): Chassis `U1-U10` (`187 kg`), Blanking Panels `13` ชิ้น
- `PWR-01`: `2,730 W` -> `9,315 BTU/h` (`x 3.412142`), `2,874 VA` (`PF 0.95`)
- N-1 PDU Check: PDU B (`32A 230V = 7,360 VA`, 80% = `5,888 VA`) -> `2,874 / 5,888 = 49%` (PASS)
- ความปลอดภัยหน้าตู้: ถอด C19 รอ `>= 5s`, ดึง Bay ตามกฎ 1 นาที Filler, RAID เลือก `Import Foreign Config`

### 3. 30s Evidence (ข้อ ข) & ถ้าทำใหม่จะเปลี่ยนอะไร
- 30s: `forms/INV-01.md` / `RACK-01.md` / `PWR-01.md` / `ROLL-01.md` / `day04/CR-2569-004`
- จุดค้นพบจริง: KVM RC25 (`30 W`) เสียบ PDU A เส้นเดียว (SPOF) และ `PWR-01` ขาดโหลด 1U 13 เครื่อง
- ถ้าทำใหม่: แก้ Cross-form Drift ใน `PWR-01` ให้ครบทุกเครื่องใน `RACK-01` และเติม `LOG-01` Day 5/6
- ถ้าทำใหม่: ทดสอบ Reboot + ปิด `Wait for F1 on Error` ใน BIOS ตั้งแต่วันลง Proxmox

### 4. กับดักที่ทำให้ตก A หรือโดนหัก B [RED]
- คิดไฟ PDU เป็น Watt (`2,730/5,888`) โดยลืมหาร `PF 0.95` หรือเอาค่า Sensor `17.5C` ใส่ช่อง BTU
- ลืมขั้นตอน **ทดสอบ Reboot เช็ก BIOS ค้าง `F1`** หลังติดตั้ง Proxmox
- กด `Clear` / `Initialize` หน้า RAID POST -> PONR ข้อมูลหายถาวร
- ถอด Bay เกิน 1 นาที หรือเอาของหนักไว้บนตู้ -> ลมร้อนตีกลับ + ตู้ล้มคว่ำ

---

## Frame 7: Capacity ของเครื่อง (Hardware Spec & Overcommit)

### 1. Part A: พูดด้วยคำตัวเอง (LO ขั้นผ่าน)
- อ่านรายงานคุณสมบัติเครื่อง: ดูครบ CPU (Core/Socket จริง), RAM ECC, ชนิด/ขนาด Disk, RAID เพื่อหาคอขวดที่หมดก่อน ไม่หารตรงๆ
- Overcommit CPU: แจก vCPU เกิน Core จริงได้ (เวลา VM ไม่รัน 100% พร้อมกัน Hypervisor สลับคิวให้) แต่ระวังคอขวดตอนพีค
- Overcommit RAM (อันตรายสุด!): แจก RAM เกินจริงเสี่ยง Swap อืดทั้งเครื่องหรือ **OOM Killer** ฆ่า VM ทิ้ง -> ห้ามทำใน Prod
- Overcommit Disk (Thin Provisioning): จองพื้นที่เกินจริงได้ ใช้จริงเฉพาะบล็อกที่เขียน (`local-lvm`) แต่ห้ามปล่อยเต็ม 100%

### 2. Part B: ตัวเลขและข้อดี-ข้อเสีย (Trade-off)
- เครื่องปลดระวาง 21 ตัวสเปกต่างกันมาก (รับได้ `1 VM` ถึง `10-50 VM`) บางตัวถูกถอด CPU ออก 1 ตัว
- Bay 14 (`x240 M5`): `128 GB RAM` แต่มีดิสก์แค่ `2x 300GB SAS` -> **Disk เต็มก่อน RAM**!
- Thin Pool Alert: ตั้งเตือนเมื่อใช้พื้นที่จริงถึง `80-85%` (ถ้าแตะ 100% VM ค้าง Read-only ทันที)
- Trade-off: Ballooning/KSM ช่วยแชร์ RAM ได้เล็กน้อย แต่แลกด้วย Latency และความเสี่ยง Host OOM

### 3. 30s Evidence (ข้อ ข) & ถ้าทำใหม่จะเปลี่ยนอะไร
- 30s: `forms/INV-01.md` (Bay 14 `128 GB`, `2x 300GB SAS`) + `docs/day0_readiness.md` (`groot` `4vCPU/16GB/50GB`)
- หน้างานจริง (W15-W16): Disk ~200-300 GB เต็มเร็ว จึงต้องอัปเกรด SSD 1.8 TB / 2 TB ให้ Blade
- ถ้าทำใหม่: ลงตารางกลางแยกความจุจริง 3 แกน (CPU/RAM/Thin Disk) ก่อนแชร์ทรัพยากรให้กลุ่มอื่น
- ถ้าทำใหม่: จับคู่เลข Slot ดิสก์หน้าเครื่องกับ `sda/sdb` + Backup VM ก่อนถอดเปลี่ยนทุกครั้ง

### 4. กับดักที่ทำให้ตก A หรือโดนหัก B [RED]
- เอา RAM รวม `128 GB` หาร `8 GB` แล้วตอบว่าใส่ได้ 16 VM ทันทีโดยไม่ดูขนาด Disk
- ตอบว่า Overcommit RAM ทำได้สบายเหมือน CPU -> พังด้วย OOM Killer และ Swap Thrashing
- ปล่อย Thin Pool (`local-lvm`) เต็ม 100% โดยไม่มี Alert เตือนที่ 80-85%
- ถอด Disk Blade ตามเลข Slot หน้าเครื่องโดยไม่เช็กว่า Proxmox OS อยู่ที่ `sda` หรือ `sdb`

---

## Frame 8: IaC ด้วย OpenTofu และ Ansible

### 1. Part A: พูดด้วยคำตัวเอง (LO ขั้นผ่าน)
- Template: แม่พิมพ์ VM ต้นฉบับ (Ubuntu Cloud Image) เตรียมไว้รอโคลน ไม่เปิดใช้งานตรง
- Linked Clone: โคลนไวในไม่กี่วิโดยใช้ดิสก์ฐานร่วมกับ Template ประหยัดพื้นที่ แต่ลบ Template ก่อนไม่ได้
- State (`.tfstate`): สมุดบัญชีที่ OpenTofu ใช้จำว่าสร้าง VM ID อะไรไว้แล้วบน Proxmox
- cloud-init: สคริปต์ตั้งค่าอัตโนมัติตอนบูตครั้งแรก (ยัด User, SSH Key, IP) ให้พร้อมรีโมททันที
- Inventory: รายชื่อเครื่อง/IP ที่ OpenTofu ส่งต่อให้ Ansible | Idempotency: รัน Ansible ซ้ำได้ผลเดิม (`changed=0`)

### 2. Part B: ตัวเลขและข้อดี-ข้อเสีย (Trade-off)
- OpenTofu ("คนสร้างบ้าน" คุม VM/Network/State) vs Ansible ("คนตกแต่งบ้าน" คุม OS/App)
- Linked Clone (`full=false` ไว ประหยัด แต่ผูก Template) vs Full Clone (`full=true` อิสระเหมาะกับ Prod)
- Destroy Order: ต้องลบ `02-instance` ก่อน `01-template` เสมอ (เพราะ Linked Clone ล็อก Template)
- `nginx stub_status` วัด Latency และ 5xx ไม่ได้ -> ต้องเสริม `nginxlog-exporter`

### 3. 30s Evidence (ข้อ ข) & ถ้าทำใหม่จะเปลี่ยนอะไร
- 30s (ถ้าทำเอง): `Makefile` / `01-template/main.tf` / `02-instance/main.tf` / `nginx.yml` / `monitoring.yml`
- กติกาข้อ ข: ถ้ากลุ่มไม่ได้รัน/ทำเองบน Bay 14 ให้เลือก **ข้อ ก** หรือ **ข้อ ค** แทน!
- ถ้าทำใหม่: ตั้ง `cpu.type = "host"` เป็นมาตรฐาน, เก็บ State บน Remote Backend + Locking
- ถ้าทำใหม่: ปิด Anonymous Access + เปิด HTTPS/SSO บน Grafana สำหรับ Production

### 4. กับดักที่ทำให้ตก A หรือโดนหัก B [RED]
- อธิบายข้ามคำใดคำหนึ่งใน 6 คำ (`Template, Linked Clone, State, cloud-init, Inventory, Idempotency`)
- ตอบข้อ ข ทั้งที่กลุ่มไม่ได้ทำจริงจนตอบ Detail ไม่ได้ -> ผิดกติกา เลือก ก/ค แทน
- ใส่ `cloud-init` บน `ide2` / `rc 2` / `nginxlog` permission -> ใช้ `sata0` + `rc in [0,2]` + `adm`
- ลืม `--privsep 0` / ลืม `import` บน `local` / ใช้ `x86-64-v2-AES` จนบูตไม่ขึ้น

---

## Frame 9: SLI, SLO, SLA และ Monitoring

### 1. Part A: พูดด้วยคำตัวเอง (LO ขั้นผ่าน)
- SLI = ตัววัดประสบการณ์ผู้ใช้จริง (เช่น เข้าเว็บได้ใน 1 วินาทีกี่ %) ไม่ใช่ดู CPU
- SLO = เป้าภายในทีม | SLA = สัญญากับลูกค้าภายนอก (ต้องหลวมกว่า SLO เพื่อเป็นกันชนกู้ทัน)
- Error Budget: โควตาเวลาล่มที่ยอมได้ ใช้แล้วไม่คืนจนหลุด Rolling Window; หมดให้งดออกฟีเจอร์
- สถาปัตยกรรม Prometheus & Grafana: Prometheus **Pull** ดึง `/metrics` จาก Exporters ทุก 15s ลง TSDB (ดึงไม่ได้=`up 0`), คำนวณกฎส่ง Alertmanager, แล้ว Grafana มาดึงไปวาดกราฟ

### 2. Part B: ตัวเลขและข้อดี-ข้อเสีย (Trade-off)
- Plane กลุ่ม 02: Avail SLO `99.9%` (`43.2m/30d`) / SLA `99.5%` (`216m`, กันชน ~3 ชม.)
- Latency SLO `99.0% <= 1.0s` (`432m`) / SLA `95.0%`
- Chaos: Sc 01 (`Avail 100%`, Latency `72.93%`), Sc 02 (`107x < 2m` ไม่ Page), Sc 04 (`~2.4m` lead)
- ใช้ Bucket Ratio (`le="1.0"`) ตั้ง SLO แทน `histogram_quantile` (กัน Interpolation เพี้ยน)

### 3. 30s Evidence (ข้อ ข) & ถ้าทำใหม่จะเปลี่ยนอะไร
- 30s: `worksheet_sli_slo_sla.md` / `slo_conclusion.md` / `prometheus.yml` / `plane_7d_baseline.png`
- Baseline 7 วัน (`1,930` จุด): Avail `100%`, Latency `99.64-100%` (`p50 25 ms`, `p99 49.5 ms`)
- ถ้าทำใหม่ (`slo_conclusion.md`): ปรับ SLO ภายในแล็บเป็น **`99.5%`** (SLA `99.0%`) ให้สมจริง
- ถ้าทำใหม่: ย้าย Prometheus/Grafana ออกนอก VM `groot` และใส่ `> 0` กันหารศูนย์ทุกกฎ

### 4. กับดักที่ทำให้ตก A หรือโดนหัก B [RED]
- ตอบว่า Prometheus เป็นระบบ Push (จริงๆ คือ **Pull Model**) หรือไม่รู้หน้าที่ของ Exporters/TSDB
- ตัด `502` จากฐานข้อมูลออกจาก SLI -> ซ่อนปัญหาผู้ใช้ ต้องนับแล้วแยก Attribution
- ขอปรับ SLO ให้งบกลับมาเขียวกลางเหตุ หรือคิดว่าแก้บั๊กแล้วงบคืนเป็น 100%
- วัดแค่ Availability 100% แล้วสรุปว่าระบบปกติ ทั้งที่ Latency พุ่ง 1.8s

---

## Frame 10: SRE x AI และเส้นทางอาชีพ

### 1. Part A: พูดด้วยคำตัวเอง (LO ขั้นผ่าน)
- งานที่ AI ช่วยได้: กรองสัญญาณเตือนซ้ำซ้อน, ค้น Runbook, สรุป Log, ร่าง Postmortem (AI เป็นตัวขยายวินัย ไม่ใช่ตัวสร้างวินัย)
- ข้อจำกัดของ AI: หา Root Cause แม่นๆ ยังไม่น่าเชื่อถือ ชอบตอบผิดอย่างมั่นใจ และ **ห้ามปล่อยสั่งแก้ระบบที่ย้อนกลับไม่ได้ (L4)**
- ตำแหน่งงาน: Traditional Ops (ดูเครื่องติดไหม) vs DevOps (ส่งโค้ดไว) vs SRE (คุมความเสถียรถึงผู้ใช้ด้วย SLO) vs Platform Eng (ทำ Golden Path ให้ทีมอื่น) vs FDE (อยู่กับลูกค้า ต่อแพลตฟอร์มเข้าข้อมูลจริงลูกค้า)

### 2. Part B: ตัวเลขและข้อดี-ข้อเสีย (Trade-off)
- DORA 2024 (`AI +25%`): Throughput `-1.5%`, Stability `-7.2%`, ไม่เชื่อโค้ด AI `39%`
- กฎเหล็ก: *"เขียนกฎตายตัวได้ ให้เขียนกฎ"* | บันได L1 (คนกด) -> L2 (Reversible + Cap/hr) -> L3 (Auto-rollback 3m)
- SRE for AI (Direction 2): วัด Quality SLI + Token Budget (`70%/80%/100%`) + Pin Model + Prompt Injection Defense
- เทียบโมเดล: Disk Forecast ให้ Lead Time `+8..9d` บน Holdout แต่เส้นตรงมองไม่เห็นความเร่ง (`12.9d` vs `10.5d`)

### 3. 30s Evidence (ข้อ ข) & ถ้าทำใหม่จะเปลี่ยนอะไร
- 30s: `week17/INT531_W17_SRE_AI_...md` + `forms/post-mortem/incident-record-2026-11-21.md`
- งานจริงกลุ่ม: ใช้ AI เป็น **Scribe** จด Timeline + ค้นคำสั่ง แต่คนตรวจสอบและกดสั่งเอง 100% (L1)
- ถ้าทำใหม่: บังคับขอแหล่งอ้างอิง `>= 3 แหล่ง` และวัดเทียบ Baseline บน Unseen/Holdout Data
- ถ้าทำใหม่: ระบบ AI ใดๆ ต้องมี Quality SLI + Pin Model Version (ห้ามใช้ `latest`) + Token Quota

### 4. กับดักที่ทำให้ตก A หรือโดนหัก B [RED]
- อ้าง DORA ว่า AI ทำให้ระบบเสถียรขึ้น / ยอมให้ AI รันคำสั่ง L4 บน Production
- สับสนว่า DevOps เหมือน SRE หรืออธิบายไม่ออกว่า **FDE** ต่างจาก **SRE** อย่างไร
- วัดระบบ AI แค่ `200 OK (180ms)` โดยไม่เช็กคุณภาพคำตอบ (เจอ Silent Model Upgrade)
- ใช้ AI ช่วยตอบระหว่างสอบ MS Teams -> ผิดกติกาการสอบโดยตรง!
