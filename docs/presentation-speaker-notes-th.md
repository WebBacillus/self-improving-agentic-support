# Presentation Speaker Notes

## การใช้งาน

- สคริปต์นี้เขียนสำหรับสไลด์ทั้งหมด 10 หน้า รวมปก
- เวลารวมเป้าหมายของฉบับเต็มประมาณ 11 นาที 15 วินาที
- ข้อความในเครื่องหมาย `[ ]` เป็นคำสั่งสำหรับผู้พูดและไม่ต้องอ่านออกเสียง
- ไม่จำเป็นต้องท่องทุกคำ สามารถใช้เป็นแนวทางเพื่อรักษาลำดับและเวลา
- คำว่า **RAG** สามารถออกเสียงว่า “แร็ก” และ **RAGAS** สามารถออกเสียงว่า “รากัส”

---

## Slide 0 — Cover

**เวลาเป้าหมาย: 20 วินาที**

### Speaker notes

สวัสดีครับ วันนี้ผมจะนำเสนอ proposal เรื่อง Autonomous Feedback-Driven Collective Experience Memory for Self-Improving Diagnostic RAG ครับ

คำถามหลักของโครงการนี้คือ เราจะทำให้ระบบ RAG เรียนรู้บทเรียนจากเคสซัพพอร์ตที่ผ่านมาโดยอัตโนมัติ แล้วนำบทเรียนนั้นไปลดการวินิจฉัยผิดซ้ำในเคสใหม่ได้หรือไม่ โดยที่ไม่ต้องเทรนโมเดลใหม่ครับ

### Transition

ก่อนอธิบายวิธีที่เสนอ ผมขอเริ่มจากปัญหาของ RAG แบบปกติก่อนครับ

---

## Slide 1 — Repeated Diagnostic Errors in Static RAG

**เวลาเป้าหมาย: 1 นาที**

### Speaker notes

RAG แบบปกติสามารถค้นข้อมูลจาก knowledge base แล้วส่งข้อมูลนั้นให้ language model ใช้ประกอบคำตอบได้ แต่ตัวระบบไม่ได้เก็บบทเรียนจากผลของบทสนทนาแต่ละครั้งโดยอัตโนมัติครับ

ปัญหานี้เห็นได้ชัดในงานวิเคราะห์อาการเสียของกล้องสมาร์ตโฮม เพราะข้อมูลสำคัญมักกระจายอยู่หลายช่วงของบทสนทนา เช่น ผู้ใช้เปลี่ยน Wi-Fi หรือไม่ กล้องมองภาพสดได้หรือไม่ การตรวจจับความเคลื่อนไหวเปิดอยู่หรือเปล่า หรือ cloud storage ผูกอยู่กับบัญชีใด

นอกจากนี้ ผู้ใช้สองคนอาจอธิบายปัญหาเดียวกันด้วยคำที่ต่างกันมาก หาก static RAG ค้นเอกสารที่เกี่ยวข้องไม่เจอในครั้งแรก มันก็ไม่มี mechanism ที่นำความผิดพลาดนั้นไปช่วยเคสถัดไป ดังนั้นจึงอาจวินิจฉัยผิดแบบเดิมซ้ำอีกครับ

[ชี้ภาพเคสสองเคสด้านขวา]

เหตุผลที่เลือก smart-camera support เป็นโดเมนทดลองคือ กลุ่ม Security and Access Controls คิดเป็น 36.32 เปอร์เซ็นต์ของรายได้ตลาด smart home ในประเทศไทยปี 2024 และเป็นกลุ่มที่มีสัดส่วนสูงที่สุดตามข้อมูลของ Grand View Research ครับ อย่างไรก็ตาม ตัวเลขนี้ครอบคลุมผลิตภัณฑ์ security และ access control ทั้งกลุ่ม ไม่ได้หมายความว่ากล้องอย่างเดียวคิดเป็น 36.32 เปอร์เซ็นต์ของยอดซื้อ

โครงการนี้จึงทดสอบว่า external experience memory จะช่วยลดการทำผิดซ้ำในเคสจำลองของโดเมนที่มีความสำคัญนี้ได้หรือไม่ครับ

### Transition

ก่อนดูวิธีแก้ ผมขอกำหนดขอบเขตว่าโครงการนี้สร้างเพื่อใคร และใครบ้างที่เกี่ยวข้องครับ

---

## Slide 2 — Project Scope and Boundaries

**เวลาเป้าหมาย: 55 วินาที**

### Speaker notes

[ชี้กรอบ In Scope และ Out of Scope]

สิ่งที่อยู่ในขอบเขตคือการทดลองแบบ offline ด้วยบทสนทนาจำลอง การเปรียบเทียบ Static RAG กับ Self-Improving RAG และวงจรอัตโนมัติสำหรับสร้าง ตรวจ และกัก memory ที่ไม่ผ่านเกณฑ์ครับ

สิ่งที่อยู่นอกขอบเขตคือผู้ใช้จริง การเชื่อมต่อกล้อง การสั่งงานบัญชี การนำระบบขึ้น production การ fine-tune และการอ้างผลด้าน customer satisfaction หรือลดต้นทุน

การจำกัดขอบเขตแบบนี้ช่วยให้เราแยกผลของ memory policy ได้ชัด และทำงานให้เสร็จภายในประมาณ 30 ชั่วโมงครับ ผลลัพธ์จึงเป็นหลักฐานจาก controlled experiment ไม่ใช่ข้อสรุปว่าระบบพร้อมใช้งานจริง

### Transition

เมื่อขอบเขตชัดแล้ว ต่อไปคือใครจะใช้ผลลัพธ์ของงานนี้ และ stakeholder แต่ละกลุ่มเกี่ยวข้องอย่างไรครับ

---

## Slide 3 — Intended Users and Stakeholder Roles

**เวลาเป้าหมาย: 45 วินาที**

### Speaker notes

ผู้ใช้งานของผลลัพธ์โครงการมีสามกลุ่มครับ นักวิจัยหรือนักศึกษาต้องการการทดลองที่ทำซ้ำได้ พร้อมข้อมูลและผลลัพธ์ อาจารย์หรือ reviewer ต้องการหลักฐานที่แยกผลของ memory intervention ได้ชัดเจน และ AI หรือ support practitioner อาจใช้ audit logs และ failure cases เพื่อศึกษาต่อว่าระบบลักษณะนี้ช่วยหรือสร้างความเสี่ยงเมื่อใด

[ชี้ stakeholder map]

ผู้วิจัยเป็นผู้พัฒนาและรายงานผล อาจารย์เป็นผู้ประเมินความเข้มงวด ทีม support หรือ practitioner เป็นผู้ที่อาจใช้ผลในอนาคต ส่วนเจ้าของเอกสารสาธารณะเป็น source-rights holder ที่เราต้องอ้างอิงและเคารพเงื่อนไขการใช้งานครับ

ลูกค้าหรือ end user ไม่ได้เป็น participant ของงานนี้ และทีม support ก็เป็นเพียง potential beneficiary ไม่ใช่กลุ่มที่เรานำมาทดลองครับ

### Transition

ต่อไปคือฐานงานวิจัยและช่องว่างที่โครงการต้องการตอบครับ

---

## Slide 4 — Research Foundations and Remaining Gap

**เวลาเป้าหมาย: 1 นาที 20 วินาที**

### Speaker notes

งานที่เกี่ยวข้องสามารถแบ่งได้เป็นสามกลุ่มหลักครับ

กลุ่มแรกคือ RAG และ query generation งาน RAG ของ Lewis และงาน doc2query แสดงให้เห็นว่าเราสามารถดึงข้อมูลภายนอกมาใช้ และสามารถสร้างรูปแบบคำถามเพิ่มเติมเพื่อช่วยลดช่องว่างระหว่างภาษาของผู้ใช้กับภาษาที่อยู่ในเอกสารได้ แต่ knowledge source โดยทั่วไปยังคงเป็นแบบ static ครับ

กลุ่มที่สองคือ Reflexion, MemoryBank และ ExpeL งานเหล่านี้แสดงให้เห็นว่า agent สามารถเก็บ feedback หรือประสบการณ์ในรูปภาษา แล้วนำกลับมาใช้กับงานภายหลังโดยไม่ต้องแก้ model weights ได้ อย่างไรก็ตาม งานเหล่านี้ยังไม่ได้ทดสอบวงจรขนาดเล็กที่เน้นการวินิจฉัยปัญหา customer support ข้ามหลายเคสแบบที่โครงการนี้สนใจครับ

กลุ่มสุดท้ายคือ self-correction และการประเมิน RAG งาน survey ของ Kamoi ชี้ว่าการให้โมเดลแก้ตัวเองโดยไม่มี external feedback ที่น่าเชื่อถือนั้นยังไม่แน่นอน ส่วน RAGAS ช่วยประเมินคุณภาพด้านความสอดคล้องกับหลักฐานและความตรงประเด็นได้

ช่องว่างที่ผมสนใจจึงเป็นการรวมองค์ประกอบเหล่านี้ให้เป็น autonomous loop ที่ตรวจสอบย้อนหลังได้ และมีคำถามวิจัยสองข้อครับ

ข้อแรก ระบบสามารถเปลี่ยนผลจากบทสนทนาที่ประเมินแล้วให้เป็น collective experience memory ที่มีหลักฐานรองรับ โดยไม่มี human approval ระหว่าง loop ได้หรือไม่

ข้อสอง memory ที่สะสมหลังแต่ละ batch ช่วยให้การวินิจฉัยเคสใหม่ดีขึ้นกว่า static RAG หรือไม่ครับ

### Transition

ต่อไปเป็นส่วนสำคัญที่สุดของโครงการ คือระบบจะสร้าง memory ขึ้นมาอย่างไรครับ

---

## Slide 5 — Autonomous Feedback and Collective Experience Memory

**เวลาเป้าหมาย: 1 นาที 45 วินาที**

### Speaker notes

[ไล่ตามแผนภาพจากต้นทาง]

เมื่อมี support case เข้ามา ระบบจะค้นทั้ง official knowledge base และ experience memory ที่มีอยู่ จากนั้นโมเดลจะส่งคำตอบในรูปแบบที่กำหนดไว้ เช่น diagnosis ID หลักฐานที่ใช้ และเหตุผลแบบสั้นครับ

หลังจากนั้น ระบบจะเปรียบเทียบ diagnosis กับ gold label ตรวจว่าดึง expected evidence มาได้หรือไม่ และใช้ RAGAS เป็นสัญญาณเสริมสำหรับคุณภาพของคำตอบ ผลเหล่านี้จะถูกส่งไปยัง automatic feedback router เพื่อเลือก action ที่เหมาะสมครับ

ถ้าระบบตอบผิดเพราะค้นหลักฐานที่ควรใช้ไม่เจอ เราจะจัดเป็น retrieval gap แล้วให้ระบบสร้าง query variations หรือรูปประโยคที่ผู้ใช้อาจใช้ถาม โดยทุก variation ต้องชี้กลับไปยัง official KB passage เดิม สิ่งนี้เรียกว่า retrieval memory ครับ

แต่ถ้าระบบดึงหลักฐานถูกแล้วแต่ยังเลือก diagnosis ผิด เราจะจัดเป็น reasoning failure แล้วสร้าง corrective instruction เช่น เมื่อไม่พบ event recording อย่าเพิ่งสรุปว่า SD card เสีย ให้ตรวจ motion detection ก่อน นี่คือ corrective memory ครับ

ก่อนเข้า memory ทุก candidate ต้องผ่าน validator ซึ่งตรวจ schema, diagnosis label, evidence ID, exact evidence span, ความสอดคล้อง และรายการซ้ำ ถ้าไม่ผ่านจะถูกส่งไป quarantine และไม่สามารถมีผลกับเคสภายหลังได้

คำว่า collective ในที่นี้จึงไม่ได้หมายถึงการเก็บ transcript ทั้งหมด แต่หมายถึง shared memory ที่รวบรวมบทเรียนซึ่งกลั่นมาจากหลายเคส แล้วเปิดให้เคสใหม่ค้นกลับมาใช้ได้ครับ

ประเด็นสำคัญคือระบบไม่ได้แก้ model weights และไม่ได้ fine-tune โมเดล การ self-improvement เกิดจากการปรับ external memory ที่ระบบค้นได้ในอนาคตครับ

### Transition

เพื่อวัดว่า memory นี้ช่วยจริงหรือไม่ ผมจะใช้การทดลองที่ควบคุมตัวแปรระหว่างสองระบบครับ

---

## Slide 6 — Required Data and Evidence Pipeline

**เวลาเป้าหมาย: 1 นาที**

### Speaker notes

ข้อมูลของโครงการเริ่มจาก official Tuya support หรือ developer pages ประมาณ 4 ถึง 6 หน้า แล้วตัดเป็น knowledge-base passages สั้น ๆ ประมาณ 10 ถึง 20 passages โดยเก็บ source URL และข้อความหลักฐานไว้อย่างชัดเจนครับ

[ชี้ data pipeline]

จาก official evidence ผู้วิจัยจะสร้าง scenario card ที่กำหนด allowed facts, distractors, gold diagnosis และ expected evidence ไว้ก่อน จากนั้น AI สอง role จึงสร้างภาษาของบทสนทนา Customer Simulator เห็น hidden scenario และเปิดเผยเฉพาะข้อมูลที่อนุญาต ส่วน Support Interviewer เห็นเพียงบทสนทนาและถามคำถามกลาง ๆ โดยไม่เห็นเฉลยครับ

ผลลัพธ์คือเคสจำลอง 24 เคส แบ่งเป็น 3 batch แต่ละเคสต้องมี gold diagnosis, expected evidence ID และ gold evidence span ที่พบได้จริงใน official passage นอกจากนี้จะเก็บ prompt รุ่นโมเดล retrieved IDs routing validation token usage และ cost เพื่อให้ตรวจย้อนหลังได้

ก่อนเริ่มทดลอง ผู้วิจัยจะตรวจว่าไม่มี facts นอก scenario ไม่มี interviewer ที่บอก diagnosis ไม่มี transcript ซ้ำ และไม่มี source-case link ที่ย้อนจาก batch ก่อนหน้าไปหาอนาคต จากนั้นจึง freeze dataset ครับ

ประเด็นสำคัญคือ AI ช่วยสร้างรูปแบบภาษาของบทสนทนา แต่ไม่ได้สร้างเฉลยของตัวเอง Gold label และหลักฐานถูกกำหนดและตรวจสอบจาก official source ก่อนทดลองครับ

### Transition

เมื่อได้ frozen dataset แล้ว เราจึงนำข้อมูลชุดเดียวกันไปทดสอบทั้งสองเงื่อนไขครับ

---

## Slide 7 — Controlled Three-Batch Experiment

**เวลาเป้าหมาย: 1 นาที 25 วินาที**

### Speaker notes

ข้อมูลทดลองจะเป็นบทสนทนาจำลองทั้งหมด 24 เคส แบ่งเป็น 3 batch batch ละ 8 เคส แต่ละเคสมีประมาณ 2 ถึง 4 turns และครอบคลุมสามกลุ่มปัญหา ได้แก่ กล้อง offline ปัญหาการดูภาพหรือบันทึกวิดีโอ และปัญหา motion alert หรือ event recording ครับ

[ชี้สองแถว Static และ Self-Improving]

จากนั้นจะเปรียบเทียบสองเงื่อนไข Static RAG ใช้ official KB แบบคงที่ตลอดทั้งสาม batch ส่วน Self-Improving RAG เริ่มด้วย KB เดียวกันและ memory ว่าง หลังจบ Batch 1 ระบบจึงสร้าง Update 1 เพื่อใช้กับ Batch 2 และ 3 และหลัง Batch 2 จึงสร้าง Update 2 เพื่อใช้กับ Batch 3 ครับ

ทั้งสองฝั่งใช้โมเดล prompt embedding retrieval setting เคส และลำดับเดียวกัน ความแตกต่างเพียงอย่างเดียวคือ memory policy

ทุกเคส gold label ความเชื่อมโยงของ pattern และหลักฐานจะถูก freeze ก่อน Batch 1 ที่สำคัญ memory จาก batch หนึ่งจะใช้ได้เฉพาะกับ batch ถัดไป และจะไม่ย้อนกลับไปให้คะแนน batch ที่สร้าง memory นั้นใหม่ วิธีนี้ช่วยลดปัญหา temporal leakage ครับ

### Transition

เมื่อได้ผลจากทั้งสองเงื่อนไขแล้ว เราจะไม่ได้ดูแค่ว่าคำตอบดีขึ้นหรือไม่ แต่จะตรวจด้วยว่า autonomous memory สร้างความเสี่ยงใหม่หรือเปล่าครับ

---

## Slide 8 — Success Measures and Safety Controls

**เวลาเป้าหมาย: 1 นาที 35 วินาที**

### Speaker notes

ตัวชี้วัดหลักคือ Paired Diagnosis Accuracy by batch เพราะทั้งสองระบบตอบเคสชุดเดียวกัน เราจึงเปรียบเทียบได้ตรง ๆ ว่าในแต่ละ batch ฝั่งใดตอบถูกมากกว่า เป้าหมายที่ตั้งไว้สำหรับ Batch 3 คือ Self-Improving RAG ตอบถูกมากกว่า Static RAG อย่างน้อยหนึ่งเคส จากทั้งหมดแปดเคสครับ ตัวเลขนี้เป็น target ไม่ใช่ผลลัพธ์ที่เกิดขึ้นแล้ว

ตัวชี้วัดที่สองคือ Repeated Diagnostic Error Rate ซึ่งดูว่าเคสใหม่ที่เชื่อมกับ pattern ก่อนหน้า ยังทำ diagnosis ผิดแบบเดิมซ้ำหรือไม่ เป้าหมายคือให้ฝั่ง self-improving มี repeated error น้อยกว่าอย่างน้อยหนึ่งเคส

นอกจากนี้จะวัด Evidence Hit Rate ว่าระบบดึง official evidence ที่ควรใช้เข้ามาใน top-k ได้หรือไม่ และวัดคุณภาพของ memory ผ่าน acceptance rate กับ contamination เป้าหมายคือ candidate ผ่าน validator อย่างน้อย 80 เปอร์เซ็นต์ และไม่พบ memory ที่มี label หรือหลักฐานไม่ถูกต้องหลุดเข้าไปครับ

RAGAS จะใช้วัด Faithfulness และ Response Relevancy เป็นสัญญาณเสริม แต่จะไม่ใช้แทน gold diagnosis หรือ expected evidence เพราะ LLM-based evaluation เองก็มีความแปรปรวนได้

ในด้าน responsible AI โครงการใช้เฉพาะ synthetic text ไม่มีข้อมูลส่วนบุคคล รหัสผ่าน ภาพจากกล้อง หรือ live stream และแยก official KB ที่แก้ไม่ได้ออกจาก experience memory ที่ระบบสร้างขึ้น ทุก routing decision และ memory update จะถูกเก็บไว้ตรวจสอบครับ

สุดท้าย ทุกเคสจะถูกวิเคราะห์ว่า memory ช่วย ทำให้แย่ลง หรือไม่เปลี่ยนแปลง หากผลรวมไม่ดีขึ้นหรือแย่ลง ก็ยังถือเป็นผลการทดลองที่มีความหมาย และจะไม่มีการเลือก rerun เฉพาะส่วนเพื่อให้ผลดูดีขึ้นครับ

### Transition

ส่วนสุดท้ายคือความเป็นไปได้ในการทำโครงการนี้ให้เสร็จภายในข้อจำกัดที่มีครับ

---

## Slide 9 — Six-Week Implementation Plan

**เวลาเป้าหมาย: 1 นาที 10 วินาที**

### Speaker notes

[ชี้ตาม Gantt chart จากซ้ายไปขวา]

โครงการมีเวลารวมประมาณ 30 ชั่วโมงใน 6 สัปดาห์ หรือเฉลี่ยสัปดาห์ละ 5 ชั่วโมงครับ

สัปดาห์แรกจะกำหนด protocol สร้าง official KB และเริ่มออกแบบ dataset จากนั้นสัปดาห์ที่สองจะสร้างและตรวจ 24 เคสให้เสร็จ แล้ว freeze dataset ก่อนเริ่มการทดลอง

สัปดาห์ที่สามจะพัฒนา Static RAG และ evaluation pipeline สัปดาห์ที่สี่จะต่อ autonomous memory loop ซึ่งประกอบด้วย feedback router, memory generator, validator และ quarantine เมื่อระบบครบแล้ว สัปดาห์ที่ห้าจึง freeze code และรันการทดลองทั้งสองเงื่อนไข ส่วนการวิเคราะห์เริ่มได้ทันทีที่ผลออกและทำต่อในสัปดาห์ที่หก พร้อมจัดทำรายงานและ offline demo ครับ

แผนนี้ใช้เวลาทำงาน 27 ชั่วโมง และกัน reserve อีก 3 ชั่วโมง งบ API ไม่เกิน 20 ดอลลาร์ โดยกัน 4 ดอลลาร์ไว้สำหรับ RAGAS ระบบจะรันบนเครื่องส่วนตัวโดยใช้ OpenAI API, ChromaDB และ Python หรือ Jupyter ครับ

ผลลัพธ์ที่คาดหวังไม่ใช่การพิสูจน์ว่าระบบพร้อมใช้งานจริง แต่เป็น autonomous memory loop ที่ตรวจสอบได้ พร้อมผลเปรียบเทียบว่า evidence-grounded experience memory ช่วยการวินิจฉัยในเคสใหม่ ไม่มีผล หรือสร้าง harmful feedback ภายใต้การทดลองที่ควบคุมไว้ครับ

ขอบคุณครับ

---

## Timing Summary

| Slide | Target time |
| :--- | ---: |
| Cover | 0:20 |
| Slide 1 — Problem and motivation | 1:00 |
| Slide 2 — Scope and boundaries | 0:55 |
| Slide 3 — Intended users and stakeholders | 0:45 |
| Slide 4 — Research gap and questions | 1:20 |
| Slide 5 — Autonomous feedback loop | 1:45 |
| Slide 6 — Required data and sources | 1:00 |
| Slide 7 — Experimental design | 1:25 |
| Slide 8 — Evaluation and safety | 1:35 |
| Slide 9 — Feasibility and work plan | 1:10 |
| **Total** | **11:15** |

## Terms to Explain Consistently

| Term | Short spoken explanation |
| :--- | :--- |
| Static RAG | RAG ที่ใช้ knowledge base คงที่และไม่เก็บบทเรียนจากเคสก่อนหน้า |
| Collective experience memory | Shared external memory ที่รวบรวมบทเรียนซึ่งผ่านการประเมินและตรวจสอบแล้วจากหลายเคส |
| Retrieval memory | รูปแบบคำถามเพิ่มเติมที่เชื่อมกลับไปยัง official KB passage เดิม |
| Corrective memory | กฎแก้ไขที่ใช้หลักฐานแยก diagnosis ที่ผิดออกจาก diagnosis ที่ควรเลือก |
| Retrieval gap | ระบบตอบผิดเพราะค้น expected evidence ไม่พบ |
| Reasoning failure | ระบบค้น expected evidence พบ แต่ยังเลือก diagnosis ผิด |
| Quarantine | พื้นที่แยก candidate ที่ไม่ผ่าน validation เพื่อไม่ให้มีผลกับเคสใหม่ |
| RAGAS | เครื่องมือประเมินคุณภาพ RAG ที่ใช้เป็นสัญญาณเสริม ไม่ใช่ตัวตัดสิน diagnosis หลัก |
| Temporal leakage | การปล่อยให้ข้อมูลจากเคสหนึ่งย้อนกลับไปช่วยประเมินเคสเดิมหรือข้อมูลในอดีต |

## Delivery Reminders

- อย่าอ่านตารางทุกช่อง ให้ชี้เฉพาะ metric หรือช่วงเวลาที่กำลังอธิบาย
- ใช้เวลามากที่สุดกับ Slide 5 เพราะเป็น contribution หลักของโครงการ
- เมื่อพูดถึงตัวเลข ให้ใช้คำว่า “เป้าหมาย” หรือ “proposed target” เสมอ
- อย่ากล่าวว่า Tuya เป็นส่วนหนึ่งของชื่อโครงการ ให้เรียกว่า experimental domain
- อย่ากล่าวว่าระบบเรียนรู้ด้วยการเทรนโมเดล ให้ย้ำว่าเป็นการเพิ่ม external memory
- ถ้าต้องลดเหลือ 9 นาที ให้ย่อรายละเอียด Literature Review ใน Slide 4 และ metric รองใน Slide 8 ก่อน แต่อย่าตัดคำอธิบาย feedback routes, data provenance หรือ temporal control
