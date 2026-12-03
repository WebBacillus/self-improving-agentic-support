# Presentation Speaker Notes

## การใช้งาน

- บทพูดชุดนี้ใช้กับ `presentation/deck.html` ในชุดไฟล์ประเมินส่วนตัว ซึ่งมี 24 สไลด์ ส่วนหลักคือสไลด์ 1–12 พูดรวม **9 นาที** และเหลือเวลาสำรองในกรอบ 10 นาที ส่วนสไลด์ 13–24 เป็น appendix ไว้ตอบคำถาม
- ตัวเลขทุกตัวมาจาก `artifacts/paired-run-v4/summary.json`
- ประโยคสั้น และพูดสไลด์ละหนึ่งประเด็น ตัวเลขในวงเล็บหลังเวลาคือเวลารวมสะสม

## สไลด์ 1 · Project Title and Selected Topic · Autonomous Feedback-Driven Collective Experience Memory for Self-Improving Diagnostic RAG

**เวลา:** 15 วินาที (รวม 0:15)

สวัสดีครับ โปรเจกต์นี้ถามว่า RAG สำหรับงานซัพพอร์ตจะเรียนรู้หาหลักฐานที่เคยพลาดได้เองไหม โดยไม่ต้องเทรนโมเดลใหม่

## สไลด์ 2 · Agenda · Agenda: the ten required topics

**เวลา:** 15 วินาที (รวม 0:30)

เด็คนี้เดินตาม 10 หัวข้อของไกด์ไลน์ ส่วนรายละเอียดอยู่ใน appendix ครับ

## สไลด์ 3 · Background and Problem Significance · Customers and FAQs use different words

**เวลา:** 55 วินาที (รวม 1:25)

ปัญหาคือลูกค้ากับ FAQ ใช้คำไม่เหมือนกัน ลูกค้าบอกว่า "เปลี่ยน Wi-Fi ใหม่ ชื่อและรหัสไม่เหมือนเดิม" แต่ FAQ ใช้หัวข้อ "อุปกรณ์ต้อง pair ใหม่หรือไม่"

ระบบค้นปกติจัด FAQ ที่ถูกไว้อันดับ 39 จาก 271 ฉบับ แต่โมเดลอ่านได้แค่ 2 อันดับแรก

เราเลือกกล้อง เพราะเป็นกลุ่มที่ทำรายได้สูงสุดในตลาด smart home ไทยครับ

## สไลด์ 4 · Project Objectives and Research Questions · Two research questions

**เวลา:** 35 วินาที (รวม 2:00)

คำถามมีสองข้อ RQ1: วงจรอัตโนมัติสร้าง memory ที่ตรวจสอบได้ไหม RQ2: memory ช่วยให้หลักฐานที่ถูกต้องไปถึงโมเดลในเคสใหม่ได้มากขึ้นไหม โดยไม่ทำให้เคสอื่นแย่ลงครับ

## สไลด์ 5 · AI Application Approach and System Development Framework · Idea: turn each miss into a search pointer

**เวลา:** 45 วินาที (รวม 2:45)

ไอเดียคือเปลี่ยนเคสที่พลาดให้เป็นตัวชี้ทาง หรือ query anchor

agent เขียนประโยคแบบที่ลูกค้าคนอื่นอาจพูด แล้วผูกไว้กับ FAQ ทางการที่ช่างยืนยันแล้ว anchor เป็นแค่ตัวชี้ โมเดลยังอ่านข้อความทางการเหมือนเดิมครับ

## สไลด์ 6 · AI Application Approach and System Development Framework · An automatic update after each batch

**เวลา:** 55 วินาที (รวม 3:40)

แต่ละเคสค้น 2 อันดับแรก แล้วโมเดลวินิจฉัย ถ้าไม่มีหลักฐานที่ถูกเลย router ส่งเคสให้ writer เขียน anchor แล้ว validator ตรวจ ID ข้อความอ้างอิงแบบตรงตัวอักษร และการซ้ำ

อัปเดตหลัง Batch 1 และหลัง Batch 2 memory สะสมไปเรื่อย ๆ และไม่มีคนอนุมัติทีละรายการครับ

## สไลด์ 7 · AI Application Approach and System Development Framework · 7 · Required Data and Data Sources · Same cases, two systems, three batches

**เวลา:** 50 วินาที (รวม 4:30)

มี 3 batch: B1 เป็นเคสต้นทาง 8 เคส ส่วน B2 และ B3 เป็นเคสเดิมแต่ใช้คำใหม่ batch ละ 8 เคส และมีเคสควบคุมกรอบสีส้มไว้เช็ก harm

ข้อมูลคือ FAQ ทางการ 271 ฉบับ และเคสสังเคราะห์ 30 เคสที่ช่างตรวจและล็อกไว้ก่อนรันครับ

## สไลด์ 8 · Key Performance Indicators and Success Metrics · Evidence found: 4/16 → 12/16

**เวลา:** 65 วินาที (รวม 5:35)

ตัววัดหลักคือ Hit@2 คือ FAQ ที่ถูกอยู่ใน 2 อันดับที่โมเดลอ่านหรือไม่

ผลคือ Hit@2 เพิ่มจาก 4 เป็น 12 ใน 16 เคส B2 จาก 2 เป็น 5 ใน 8 และ B3 จาก 2 เป็น 7 ใน 8 มีเคสที่ดีขึ้น 8 เคส และไม่มีเคสแย่ลงครับ

## สไลด์ 9 · Key Performance Indicators and Success Metrics · Memory pulls the right FAQ up

**เวลา:** 50 วินาที (รวม 6:25)

อันดับของ FAQ ที่ถูกขยับขึ้นชัดเจน เช่น 39 เป็น 1, 25 เป็น 2 และ 15 เป็น 1 ค่า MRR เพิ่มจาก 0.276 เป็น 0.705 ครับ

## สไลด์ 10 · Key Performance Indicators and Success Metrics · The loop ran twice and memory grew to 27 anchors

**เวลา:** 50 วินาที (รวม 7:15)

ตอบ RQ1 ครับ หลัง B1 ได้ anchor 18 ประโยค หลัง B2 ได้เพิ่ม 9 รวม 27 ทั้งหมดผ่านการตรวจ

anchor ที่สร้างหลัง B2 ช่วย B3 ได้จริง เช่นเคส QR แสดงว่าระบบเรียนรู้สะสมได้

## สไลด์ 11 · Ethics, Privacy, Security, and Responsible AI · Controls: 0 of 6 harmed

**เวลา:** 50 วินาที (รวม 8:05)

เคสควบคุมทั้ง 6 เคสไม่มีเคสไหนแย่ลง

มีผลข้างเคียงหนึ่งจุด ในเคส HUAWEI มี anchor ของ Samsung ข้ามมา ทำให้อันดับตกจาก 4 เป็น 5 แต่ Hit@2 ไม่เปลี่ยน เราจึงรายงานไว้ตรง ๆ ครับ

## สไลด์ 12 · Work Plan, Expected Outcomes, and References · Takeaways

**เวลา:** 55 วินาที (รวม 9:00)

สรุปสามข้อครับ

1. วงจรทำงานได้จริง ได้ 27 anchor โดยไม่มีคนอยู่ในลูป
2. ช่วย retrieval ชัดเจน 4 เป็น 12 ใน 16 และไม่ทำร้ายเคสควบคุม
3. ขั้นต่อไปคือเพิ่มจำนวนเคส ใช้ข้อมูลซัพพอร์ตจริง และกันไม่ให้ anchor ข้ามรูปแบบปัญหา

ข้อจำกัดอยู่ใน appendix ขอบคุณครับ

## สไลด์ 13 · Supporting detail for the required topics · Appendix

ใช้ตอบคำถามเท่านั้น ไม่จับเวลา: ใช้นำทางไปยัง A1–A11 ตามคำถาม

## สไลด์ 14 · Scope, Target Users, and Stakeholders · A1 · Scope

ใช้ตอบคำถามเท่านั้น ไม่จับเวลา: ทำแบบ offline เท่านั้น ไม่มีลูกค้าจริง ไม่ fine-tune ไม่ปรับ prompt

## สไลด์ 15 · Scope, Target Users, and Stakeholders · A2 · Target users and stakeholders

ใช้ตอบคำถามเท่านั้น ไม่จับเวลา: ผู้ใช้ผลงานคือกรรมการและผู้ปฏิบัติงานซัพพอร์ต ส่วนทีมซัพพอร์ตเป็นผู้ได้ประโยชน์ในอนาคต

## สไลด์ 16 · Related Work and Literature Review · A3 · Related work and the gap

ใช้ตอบคำถามเท่านั้น ไม่จับเวลา: ต่อยอดจาก RAG, doc2query, Reflexion, ExpeL และ MemoryBank gap ที่ปิดคือ feedback ภายนอกที่ตรวจสอบได้ ตาม Kamoi et al.

## สไลด์ 17 · Ethics, Privacy, Security, and Responsible AI · A4 · Ethics, privacy, security, responsible AI

ใช้ตอบคำถามเท่านั้น ไม่จับเวลา: ข้อมูลสังเคราะห์ ไม่มี key ใน repo ล็อกคำตอบด้วย hash และรายงานตามจริงโดยไม่รันซ้ำ

## สไลด์ 18 · Work Plan, Expected Outcomes, and References · A5 · Planned work plan

ใช้ตอบคำถามเท่านั้น ไม่จับเวลา: แผน 6 สัปดาห์ตาม proposal 27 ชั่วโมงบวกสำรอง 3 และงบ API 20 ดอลลาร์ สไลด์นี้คือแผน ไม่ใช่วันที่ทำจริง

## สไลด์ 19 · Work Plan, Expected Outcomes, and References · A6 · Expected outcomes, delivered

ใช้ตอบคำถามเท่านั้น ไม่จับเวลา: ส่งมอบครบ 4 ข้อ

## สไลด์ 20 · Work Plan, Expected Outcomes, and References · A7 · References

ใช้ตอบคำถามเท่านั้น ไม่จับเวลา: รายการอ้างอิงฉบับเต็มอยู่ในรายงาน

## สไลด์ 21 · Required Data and Data Sources · A8 · Fixed knowledge, frozen answer key

ใช้ตอบคำถามเท่านั้น ไม่จับเวลา: 271 FAQ, 127 ฉบับที่ approved ใช้เป็นหลักฐาน, 30 เคส, threshold 0.49 จากข้อมูล dev (ถูก 30/32)

## สไลด์ 22 · Key Performance Indicators and Success Metrics · A9 · What counts as success

ใช้ตอบคำถามเท่านั้น ไม่จับเวลา: Hit@2 (หลัก), Hit@5, rank/MRR และ harm

## สไลด์ 23 · Work Plan, Expected Outcomes, and References · A10 · Offline back-office view

ใช้ตอบคำถามเท่านั้น ไม่จับเวลา: เปิด demo จริงได้จากไฟล์ back-office.html: walkthrough เริ่มจาก B1-NEWNET ไปจนถึง B3-QR

## สไลด์ 24 · Ethics, Privacy, Security, and Responsible AI · A11 · What this does not show

ใช้ตอบคำถามเท่านั้น ไม่จับเวลา: มีแค่ 16 เคส linked, ข้อมูลสังเคราะห์, threshold ทับกัน 30/32, anchor ข้าม pattern และ writer ไม่ deterministic, ใช้โมเดลเดียว

## คำถามที่อาจถูกถาม

1. **ทำไม trigger ไม่ดูว่าคำตอบถูกหรือผิด**
   งานนี้วัดเรื่อง retrieval trigger จึงดูแค่ว่าหลักฐานที่ถูกต้องหลุดเข้าไปถึงโมเดลหรือไม่ เพราะ label ที่เลือกจากตัวเลือกจำกัดอาจถูกได้แม้ไม่มีหลักฐาน
2. **threshold 0.49 เลือกอย่างไร**
   คาลิเบรตจากคู่ข้อมูล development ที่แยกจาก benchmark ด้วยกฎที่ตั้งไว้ล่วงหน้า ได้ผลถูก 30 จาก 32 คู่ แล้ว pin ค่าไว้ก่อนรัน
3. **ทำไมไม่วัด diagnosis**
   ระบบบันทึก label ไว้ แต่ label ถูกเลือกจาก 8 ตัวเลือกที่กำหนดไว้ จึงเดาได้ง่าย และไม่ได้บอกว่าแก้ปัญหาได้จริงหรือไม่ เราจึงวัดที่หลักฐาน ซึ่ง FAQ ทางการมีขั้นตอนการแก้อยู่
   ถ้าถูกถามเรื่องเป้าด้าน diagnosis: เป้าด้าน diagnosis ไม่ผ่านเพราะ ceiling ไม่มีเคสไหนแย่ลง
4. **จำนวนเคสพอไหม**
   ไม่พอสำหรับข้อสรุปทางสถิติ เรารายงานเป็นผลระดับเคสของ proof of concept
5. **ข้อมูลสังเคราะห์เชื่อถือได้แค่ไหน**
   เขียนจากรูปแบบปัญหาจริงในเอกสาร Tuya และช่างตรวจทุกเคส แต่ไม่ใช่ข้อมูลลูกค้าจริง จึงต้องทดสอบกับข้อมูลจริงต่อไป
6. **ผลข้างเคียงของ HUAWEI ถือเป็น harm ไหม**
   ตามนิยามที่ตั้งไว้ล่วงหน้าไม่นับ เพราะ Hit@2 ไม่เปลี่ยน แต่เรารายงานไว้ เพราะแสดงว่า anchor ข้ามรูปแบบปัญหาได้
7. **ทำไมมี 3 batch**
   เพื่อดูว่า memory สะสมข้าม batch ได้หรือไม่ ซึ่งได้ผลจริงในเคส QR และ EVENT ของ Batch 3 protocol ขยายเป็น 3 batch ก่อนรันครั้งที่รายงาน และรันครั้งเดียว
8. **ทำงานตามไทม์ไลน์อย่างไร**
   ตอบตามจริง สไลด์ A5 คือแผนตาม proposal ไม่ใช่บันทึกวันที่ทำงาน ห้ามอ้างวันที่ที่ไม่ได้เกิดขึ้นจริง
