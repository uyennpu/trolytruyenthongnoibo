---
name: anh-cuon-tho-cung-event
description: DẠNG ẢNH CUỘN (kênh có 2 dạng video: dung-video-tho-cung-event, dung-video-sep-giao-viec). Dựng bộ ảnh cuộn (carousel) 8 slide, size 1080x1440, cho kênh Thở Cùng Event của Uyên theo series "Từ điển thuật ngữ ngành event". Dùng khi Uyên nói ảnh cuộn, carousel, từ điển sự kiện, từ điển thuật ngữ, làm phần 2, phần 3, hoặc đưa danh sách thuật ngữ event cần làm slide. Gồm quy trình duyệt kịch bản, thiết kế, code dựng và checklist kiểm tra.
---

# Ảnh cuộn Thở Cùng Event

Kênh do Uyên (nhân vật Mây, đám mây hồng đeo headset) làm để xây hình ảnh người làm event có nghề và tăng follow. Giọng: trẻ trung, năng động, chuyên nghiệp, câu ngắn, ít emoji.

## 1. Đầu vào cần có
Hỏi Uyên đủ các mục sau trước khi viết. Mục nào đã có thì không hỏi lại.
- Series và phần số mấy (ví dụ: Từ điển thuật ngữ, phần 3).
- Danh sách 6 thuật ngữ, kèm nghĩa tiếng Việt. Nếu Uyên chưa có, đề xuất 6 từ xếp độ khó tăng dần, có 1 cặp dễ nhầm.
- Ví dụ thực tế cho từng thuật ngữ. Chuyện thật của Mây chỉ lấy từ lời Uyên kể.
- Có ảnh thực tế dùng được không, và slide nào dùng.
- Ngày đăng (ảnh cuộn đăng 12h trưa).

## 2. Các bước làm
1. Viết **kịch bản từng slide** (chữ trên slide, ví dụ, ghi chú hình) và gửi Uyên duyệt. DỪNG, chưa dựng khi chưa được duyệt.
2. Sau khi duyệt: sửa danh sách `T` trong `scripts/build_slides.py` (và bìa, số phần, slide chốt).
3. Chạy `python3 scripts/build_slides.py <thư_mục_ra>` rồi `node scripts/render.js <thư_mục_ra>`. Cần Playwright + Chromium và font Inter.
4. Xem lại cả 8 ảnh theo checklist ở mục 6. Sửa nếu có lỗi.
5. Gửi file trực tiếp trong chat cho Uyên xem trước. Chưa đẩy lên web hay Bàn Sếp cho tới khi Uyên chốt.
6. Hỏi Uyên có cần caption không (3 phương án: năng động, tinh tế, sáng tạo).
7. Nếu Uyên chỉnh kịch bản qua chat: sửa xong → cập nhật skill → rồi mới đưa lên Bàn Sếp. Xong hẳn một bộ mới sang bộ kế.

## 3. Quy cách đầu ra
- 8 ảnh PNG, **1080×1440** (3:4), đặt tên `slide_01.png` … `slide_08.png`, đăng đúng thứ tự.
- Slide 1: bìa "6 THUẬT NGỮ EVENT PHẢI BIẾT", nhãn "PHẦN N" màu hồng, câu phụ trên nền vàng, Mây cầm kính lúp.
- Slide 2–7: mỗi thẻ có số NN/06, tên thuật ngữ, chip "(n.)" + nghĩa Việt, mục "Vai trò" (định nghĩa 1 câu), ô "Ví dụ thực tế" (tối đa khoảng 4 dòng), icon vẽ vector bên phải tiêu đề.
- Slide 8: "Bạn đã “bỏ túi” đủ 6 thuật ngữ chưa?" + mời comment thuật ngữ muốn xem tiếp.
- Nhãn đầu mọi slide: "TỪ ĐIỂN THUẬT NGỮ NGÀNH EVENT". Chân trang: "@thocungevent · Phần N".
- Màu: nền xanh #C1DDF3, thẻ kem #FDF9F3 rộng 960px viền navy #1E2A5E, nhấn hồng #F29BB0 và vàng #FBB92D.
- Chữ phải là **chữ thật dựng bằng HTML**, tuyệt đối không dùng ảnh AI vẽ chữ (hay sai dấu tiếng Việt).
- Cặp thuật ngữ dễ nhầm nên có 1 slide so sánh hai cột (ví dụ Agenda vs Run of Show).

## 4. Điều cấm
- Không tự bịa chuyện thật hay trải nghiệm của Mây.
- Không số tiền, tên công ty, logo công ty thật.
- Không dựng khi kịch bản chưa được Uyên duyệt.
- Không cập nhật lên web khi Uyên chưa chốt.
- Không dùng quá nhiều emoji hay tiếng lóng.

## 5. Ví dụ mẫu
Xem `references/vi-du-mau.md`: bộ phần 1 (Check-in, Floor Plan, RSVP, Run of Show, Cue, Technical Rider) và bộ phần 2 (Agenda, Agenda vs Run of Show, Briefing, Rehearsal, Plan B, Site Survey), mỗi từ có định nghĩa và ví dụ đã được Uyên duyệt.

## 6. Checklist kiểm tra trước khi gửi
- [ ] Đủ 8 slide, đúng 6 thẻ, số trang NN/06 liền mạch.
- [ ] Soát dấu tiếng Việt và chính tả từng slide.
- [ ] Không có chữ bị đè lên chân trang, icon, hay đường cong hồng (đặc biệt thẻ tiêu đề 2 dòng và ví dụ dài).
- [ ] Nhãn đầu slide và chân trang ghi đúng số phần.
- [ ] Ví dụ có số liệu (ngày, giờ, số bàn): đã hỏi Uyên giữ hay đổi sang cách nói chung.
- [ ] Đã hỏi về ảnh thực tế và chuyện thật của Mây.
- [ ] Đã gửi file trong chat để Uyên xem trước.

## 7. Mini-series khác (ngoài Từ điển thuật ngữ)
Uyên xoay nhiều mini-series ảnh cuộn. **Series mới vẫn dựng đúng mẫu thẻ cũ** (nền xanh, thẻ kem viền navy, tiêu đề nghiêng đậm gạch chân hồng, icon vector bên phải, hộp nét đứt, Mây ở bìa và slide kết, đồi navy và chân trang). Trước khi dựng series mới, **mở ảnh cũ trong repo để đối chiếu** (`thocungevent_phan2_tuthuatngu_1080x1440/`), đừng tự nghĩ ra kiểu khác (26/12/2026 Uyên đã nhắc: "dựng giống những ảnh cũ").
- **Tất niên nên có gì, phần "5 trò chơi nên có trong tiệc tất niên"** (26/12/2026, 7 slide: bìa, 5 trò, kết): mã dựng `scripts/build_tro_choi_tat_nien.py` (đọc `build_slides.py` để lấy mascot, CSS, mẫu thẻ). Thẻ trò chơi: nhãn "TẤT NIÊN NÊN CÓ GÌ", số NN/05, tên trò 2 dòng, icon, câu giới thiệu, hộp "CÁCH CHƠI" đánh số 1–3 (hoặc 4). Chân trang "@thocungevent · Tất niên nên có gì". Kịch bản do Uyên viết, giữ nguyên lời, chỉ bỏ emoji trên bìa (để ở caption).
- Số slide không cố định 8: tuỳ kịch bản Uyên.
- Chữ trên slide phải **ngắn**: mỗi ý trong "Cách chơi" tối đa khoảng 60 ký tự (Uyên nói "hơi nhiều chữ" ở bản đầu, 26/12/2026), cỡ chữ 40 px. Rút gọn lời nhưng giữ ý của Uyên, và nói rõ đã rút gọn.
- Kiểu "3 bước ngắn" (Uyên chốt 26/12/2026): mỗi trò đúng 3 bước, mỗi bước 3–6 chữ, chữ 48 px; slide kết chỉ có tiêu đề và một câu hỏi; phần văn dài chuyển sang caption.
- Bản "hấp dẫn hơn" (26/12/2026): mỗi trò một màu riêng (hồng, vàng, tím, xanh, cam), icon to trên nền tròn, 3 bước là 3 thẻ trắng viền navy có bóng đổ màu, confetti, Mây nhỏ ở góc. Vẫn giữ khung thẻ, nhãn, chân trang của mẫu cũ.
- **5 IDEA hợp lực (nghi thức khai tiệc BOD và Trưởng phòng, 30/12/2026)**: mã `scripts/build_idea_hop_luc.py` (cần `build_tro_choi_tat_nien.py` và `build_slides.py` cùng thư mục). Thẻ gồm: nhãn IDEA NN, tên, câu giới thiệu, 2 bước, khung vàng THÔNG ĐIỆP, dòng "Gợi nhớ" năm cũ. Kịch bản Uyên gửi đánh số IDEA 01, 03, 02, 04, 05 theo thứ tự slide; giữ đúng nhãn của Uyên và nhắc Uyên kiểm tra.
- Quy tắc chữ hoa (Uyên nhắc 30/12/2026): "in hoa thì in hoa hết, không thì thôi". Bìa in hoa như bộ cũ; tiêu đề thẻ và slide kết viết thường (chữ đầu hoa), không trộn.
