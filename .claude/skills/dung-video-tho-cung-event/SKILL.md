---
name: dung-video-tho-cung-event
description: DẠNG VIDEO 1 (Mây kể, giọng Hoài My từ 26/12/2026; trước đó giọng Uyên thu). Dựng video dọc 9:16 (dưới 1 phút) cho kênh TikTok Thở Cùng Event của Uyên, kiểu Tập 0 - nền xanh kẻ ô, thanh tiến độ, tiêu đề cam viền đậm, linh vật Mây đổi biểu cảm, phụ đề tô theo giọng, thẻ logo cuối. Dùng khi Uyên nói dựng video, làm video, dựng tập, đưa file giọng thu, hoặc "làm như mọi ngày". Nếu Uyên nói dạng Sếp giao việc – Mây giải quyết (giọng Hoài My, Long) thì dùng skill dung-video-sep-giao-viec. Gồm quy trình duyệt kịch bản, bảng phông chữ đã chốt, cách canh giờ theo giọng, quy cách xuất và checklist.
---

# Dựng video Thở Cùng Event (kiểu Tập 0)

Kênh: @thocungevent. Kênh có 2 dạng video và 1 dạng ảnh cuộn: video Mây kể (skill này), video hội thoại `dung-video-sep-giao-viec`, ảnh cuộn `anh-cuon-tho-cung-event`. Linh vật không mặt: **Mây**, đám mây hồng đeo tai nghe. Uyên là người thu giọng, Mây chỉ là hình.
Khi Uyên nói "dựng video" hoặc "làm như mọi ngày" thì làm theo skill này, không hỏi lại những điều đã ghi ở đây. Chỉ hỏi những gì còn thiếu (xem mục Đầu vào).

## 0. Giọng (đổi ngày 26/12/2026)
Uyên chốt: **mọi video dùng Mây = Hoài My**, không còn thu giọng Uyên, vì nhiều giọng nghe mệt (sếp ở dạng hội thoại là Long, xem skill `dung-video-sep-giao-viec`). Hệ quả:
- **Không cần file giọng Uyên.** Duyệt kịch bản xong, mình tạo giọng Hoài My từng câu bằng `../dung-video-sep-giao-viec/scripts/tao_giong_edge.py` (tất cả câu `"who":"may"`), cho Uyên nghe thử trước khi dựng. Chưa kiểm chứng giọng này trùng giọng "Hoài My" trên speechgen.io; nếu Uyên muốn đúng giọng speechgen thì Uyên tạo MP3 từ lời đã duyệt rồi gửi lại, dựng như cũ.
- Mục 2 "giữ nguyên giọng, không cắt hơi, cân -16 LUFS" áp dụng cho **giọng Uyên thu** (tập cũ). Với giọng máy: không cần xử lý hơi thở, chỉ cân âm lượng về -14 đến -16 LUFS; câu dài ngắt nhịp bằng dấu câu, khoảng nghỉ giữa câu 0,2–0,4 giây.
- Canh giờ phụ đề (mục 6): mỗi câu một file nên **mốc đầu và cuối từng câu chính xác** (độ dài lấy từ `gio.json`); chỉ còn chia giờ từng chữ trong câu bằng nhịp âm tiết. Vẫn dời sớm 0,25 giây và không để phụ đề đi sau giọng.
- Đạo cụ cũ: tập đã đăng bằng giọng Uyên giữ nguyên, chỉ tập mới dùng Hoài My.

## 1. Đầu vào cần có
1. **Kịch bản đã được Uyên duyệt.** Chưa duyệt thì chưa dựng. Duyệt xong mới tiếp.
2. **Giọng:** từ 26/12/2026 là Hoài My tạo bằng máy (mục 0), không cần Uyên thu. Nếu Uyên vẫn gửi file giọng thu (.mov, .m4a, .mp4) thì chỉ lấy tiếng, bỏ hình.
3. **Ảnh thực tế:** hỏi một lần "Có ảnh thật muốn chèn không?". Không có thì dựng toàn bằng Mây. Tập "Vào nghề" Uyên đã chốt: không dùng ảnh thật, vẽ nét vector.
4. **Hook chữ to giây 0** do Uyên chọn trong 2–3 phương án.
5. Có video mẫu mới của Uyên gửi thì **xem lại video mẫu** (trích khung bằng ffmpeg) trước khi dựng, đừng tự đoán kiểu. Khi **dựng lại video cũ**, xem cả **chuyển động** (trích từng khung quanh chỗ đổi đoạn, so khung giữa đoạn), không chỉ hình tĩnh: bản dựng lại thiếu hiệu ứng là lỗi đã gặp (14/12/2026), xem mục 11.

## 2. Luật cứng của kênh
- Dưới **1 phút**. Hook bằng chữ to ngay giây 0.
- **Giữ nguyên giọng Uyên:** không cắt hơi thở, không lọc, chỉ cân âm lượng về khoảng -16 LUFS (file gốc thường chạm trần 0 dB). Nhạc không lời Uyên tự thêm trong TikTok, mức 10–15%.
- **Không số tiền, không tên công ty, không logo, không ảnh công ty.** Không hứa tặng file.
- **Kinh nghiệm của Mây chỉ lấy từ lời Uyên.** Không bịa chuyện.
- Giữ logic của Uyên, chỉ chuốt câu. Kết bằng "Mình là Mây, và mình thở cùng Event".
- Phụ đề phải **đúng từng chữ Uyên đọc** (dùng chữ Uyên gửi). Không sửa chữ.

## 3. Quy trình
1. Kịch bản Uyên duyệt → hỏi ảnh thật.
2. Nhận giọng → đo độ dài, đo âm lượng (`ffprobe`, `loudnorm`).
3. Chia kịch bản thành **beat** (mỗi vế câu một beat): tiêu đề 2–3 từ, biểu cảm Mây, đạo cụ, từ khoá cam.
4. Canh giờ (mục 6) → dựng khung → xuất mp4.
5. **Gửi bản xem trước trong chat.** Chưa cập nhật web hay Bàn Sếp khi Uyên chưa xác nhận.
6. Uyên sửa → làm lại → duyệt xong: **cập nhật skill trước, rồi mới đưa lên Bàn Sếp.** Mỗi lần một tập.
7. Caption và câu ghim đi kèm, soát checklist ở mục 9.

## 4. Quy cách hình (1080×1920, 30 fps)
Toàn bộ vẽ bằng SVG, xuất ảnh bằng Playwright, ghép bằng ffmpeg.
- **Nền:** #C5DDF2, kẻ ô 36 px màu #B6D1EA.
- **Trên cùng:** avatar tròn Mây (tâm 540,238), dưới là **thanh tiến độ** từ x=140 đến 940 ở y=318: đường navy, phần đã chạy màu #DE5434, chấm vàng #F2B33D.
- **Tiêu đề:** 2–3 dòng, ngắn, đổi theo từng ý. Chữ #DE5434, viền navy #262A40, bóng navy lệch 6×8 px, giãn chữ 3 px (xem bảng phông).
- **Mây to** giữa khung (khoảng 420–640 px), kèm đạo cụ ở hai bên hoặc phía trên. Đạo cụ vẽ nét navy 8 px, phẳng, không bóng.
- **Biểu cảm Mây:** `happy` (mắt cười, miệng cười), `worry` (mắt tròn, mày xếch, giọt mồ hôi, miệng "o"), `think` (mắt nhìn lên, miệng gợn sóng), `wow` (mắt tròn to, miệng "o"). Đổi biểu cảm theo cảm xúc của câu.
- **Phụ đề:** 2 dòng, giữa, y≈1560, tối đa 40 ký tự mỗi dòng. **Mỗi chữ đổi màu đúng lúc Uyên đọc tới.** Quy tắc tô (đối chiếu video Tập "Vào nghề" cũ): chưa đọc #8F9BBD; **hai chữ vừa đọc sáng cam #DE5434**; đọc xong về navy #262A40, riêng từ khoá giữ cam. Từ khoá **chưa đọc vẫn xám**, không cam sẵn.
- Vùng dưới khoảng 300 px để trống cho giao diện TikTok.
- **Thẻ cuối** 1,3 giây: nền kem #F9F3E6, avatar tròn Mây, "Thở Cùng Event" (Itim), "@thocungevent" (Nunito).
- Ảnh tham khảo kiểu: `references/tap0-mau-3-khung.png`.

## 5. Bảng phông chữ đã chốt (Tập 0, xác định 12/12/2026)
| Vị trí | Phông | Độ đậm | Cỡ | Màu và kiểu |
|---|---|---|---|---|
| Tiêu đề video | **Itim** | Regular 400 | 104–124 px | Chữ #DE5434, viền navy #262A40 dày 22% cỡ chữ (khoảng 27 px), bóng navy lệch phải-dưới, giãn chữ 3 px. Đã đối chiếu từng nét chữ với khung Tập 0 Uyên gửi 12/12 |
| Phụ đề, chữ nhỏ trên hình, @thocungevent | **Nunito** | ExtraBold 800 | 46 px (phụ đề), 34–54 px (chữ trên hình) | Navy #262A40, chưa đọc #8F9BBD, từ khoá #DE5434 |
| Thẻ logo cuối, tên văn phòng | **Itim** | Regular 400 | 96 px (thẻ cuối) | #DE5434, viền navy 3 px |

Màu: cam đỏ #DE5434, navy #262A40, xám xanh #8F9BBD, vàng #F2B33D, hồng Mây #F7C9D4, xanh nền #C5DDF2, kem #F9F3E6.
Phông tiêu đề là **Itim**, xác định bằng cách ghép nét chữ R, Y, G, Ề, Ộ với khung Tập 0. Baloo 2 (bản cũ) là đoán sai, đã bỏ.
Tất cả phông miễn phí (Google Fonts, gói npm `@fontsource`, có sẵn bộ tiếng Việt). Mẫu ảnh cuộn cũ dùng Inter, bản này thay bằng bộ trên khi Uyên đồng ý đổi.

## 6. Canh giờ phụ đề theo giọng (không có nhận dạng giọng nói)
Phiên Claude Code thường không tải được mô hình nhận dạng giọng. Làm như sau:
1. `ffmpeg -af silencedetect=noise=-18dB:d=0.18` để lấy các **khoảng ngắt**.
1b. Tìm **nhịp âm tiết** (băng 250–3500 Hz, làm mượt σ=2.5, đỉnh cách nhau ≥ 80 ms). Tiếng Việt mỗi chữ là một âm tiết nên mỗi đỉnh ≈ một chữ.
2. Tính trục thời gian "chỉ phần có tiếng" (bỏ các khoảng ngắt ≥ 0,2 giây).
3. **Ghép tay từng khoảng ngắt với chỗ ngắt trong lời** (làm trong khối `SEG` của mã mẫu: mỗi dòng là một đoạn nói liền kèm giờ bắt đầu, hết). Ghép tự động theo dấu câu đã sai lệch tới 4 giây ở tập "Vào nghề" (lệch một khoảng ngắt là kéo lệch cả phần sau), nên **không dùng tự động**. Kiểm tra: mỗi đoạn nên đạt 3,5–7 chữ/giây; ngoài khoảng đó là ghép nhầm. Giọng đôi khi ngắt ở chỗ không có dấu câu (ví dụ sau "yêu thích"), ngắt khi chưa tới dấu phẩy cũng được tính. Mốc đổi tiêu đề so với video cũ (nếu có) phải lệch dưới 0,3 giây. Bản mẫu cũ ghép tự động giữ lại trong lịch sử git (commit 906ac59).
4. Giữa hai mốc, chia đều các chữ theo thời gian có tiếng, rồi **bám từng chữ vào đỉnh âm tiết gần nhất** bằng quy hoạch động (bỏ qua chữ hoặc đỉnh thừa). Dời sớm 0,25 giây (0,06 vẫn bị giọng đi trước, Uyên đã báo) để **phụ đề không bao giờ đi sau giọng**. Cảnh đổi ở chữ đầu của mỗi beat.
5. Nói thật với Uyên: canh theo giọng là ước lượng. Hỏi Uyên đoạn nào lệch (ví dụ "giây 30–35"), rồi sửa lại.
Kết quả tốt nhất khi ghép được ≥ 70% khoảng ngắt với dấu câu. Chạy mẫu trong `references/vi-du-tap-vao-nghe-build.py`.

## 7. Cách chạy
```bash
mkdir -p work && cd work
npm i @fontsource/nunito @fontsource/itim
python3 ../scripts/tao_font_css.py .
cp ../references/vi-du-tap-vao-nghe-build.py build.py   # sửa SENT, SEG (giờ ghép tay), BEATS (tiêu đề, hình, từ khoá), END_AUDIO
WORK=. VOICE=giong.wav END_AUDIO=<độ_dài_giọng> python3 build.py   # ra fr/f0000.svg... (30 fps) và card.svg
NODE_PATH=$(npm root -g) node ../scripts/render_anim.js . 4      # fr/*.jpg, card.png (~45 giây cho 1700 khung)
NORM=0 ../scripts/ghep_anim.sh . giong.wav <độ_dài_giọng> ra.mp4   # NORM=0 nếu giọng đã cân sẵn, bỏ NORM để cân -16 LUFS
```
Cần Playwright + Chromium, ffmpeg, `npm`. Bản tĩnh cũ (`render_frames.js`, `ghep_video.sh`) chỉ còn để tham khảo, **không dùng cho video chính thức** vì thiếu hiệu ứng (mục 11).

## 8. Điều dễ sót
- Quên cân âm lượng: file giọng gốc dễ bị rè.
- Tiêu đề quá dài đè lên đạo cụ: giữ 2–3 dòng, mỗi dòng dưới 18 ký tự.
- Hook ở đầu và nội dung phần sau phải trả lời cùng một câu hỏi.
- Video v3 bị ngắt lúc chạy ffmpeg: luôn kiểm tra độ dài file ra bằng `ffprobe` trước khi gửi.
- **Cấm kỵ: phụ đề đi sau giọng.** Phụ đề phải trùng hoặc sớm hơn giọng, không bao giờ trễ.
- Không đăng thay Uyên. Không đưa lên Bàn Sếp khi chưa được xác nhận.

## 9. Checklist trước khi gửi bản xem trước
- [ ] Độ dài < 60 giây (kể cả thẻ cuối nếu muốn gọn, tối đa khoảng 58 giây).
- [ ] Hook chữ to có ngay giây 0.
- [ ] Phụ đề đúng từng chữ Uyên gửi.
- [ ] Không số tiền, tên công ty, logo, ảnh công ty.
- [ ] Có câu kết "Mình là Mây, và mình thở cùng Event".
- [ ] Giọng giữ nguyên, âm lượng ~ -16 LUFS, không rè.
- [ ] Phông đúng bảng mục 5.
- [ ] Có hiệu ứng mục 11 (xem khung liền nhau quanh một chỗ đổi đoạn), xuất 30 khung/giây.
- [ ] Mốc đổi đoạn khớp khoảng ngắt của giọng; mỗi đoạn nói 3,5–7 chữ/giây.
- [ ] Đã nói rõ phần nào là ước lượng.

## 11. Hiệu ứng chuyển động (đo từ video Tập "Vào nghề" cũ, 14/12/2026)
Uyên báo "hiệu ứng chưa chạy" khi bản dựng lại chỉ đổi hình theo chữ. Video phải xuất **30 khung/giây thật**, mỗi khung vẽ lại theo thời gian `t`. Làm bằng CSS animation trong SVG, đặt `animation-play-state: paused` và `animation-delay` âm bằng tuổi của phần tử, nên khung nào cũng tính được độc lập (mã mẫu có sẵn lớp `.pp`, `.tp`, `.bob`):
- **Đổi đoạn tiêu đề:** hình cũ cắt thẳng, hình mới **bật to dần từ ~10% lên 100% có nảy nhẹ** (~0,45 giây, `cubic-bezier(.3,1.55,.5,1)`); tiêu đề bật từ 55% (~0,34 giây). Đổi đoạn phụ đề trong cùng một tiêu đề thì không bật lại.
- **Đạo cụ** (?, bóng, tim, lịch, thẻ, bộ ba Mây, nhịp tim) bật lần lượt sau Mây, cách nhau 0,09 giây.
- **Mây phập phồng** liên tục: co dãn theo chiều dọc ~4%, chu kỳ ~1,9 giây, neo ở đáy.
- **Phụ đề tô theo giọng** theo quy tắc ở mục 4. Thanh tiến độ chạy mượt từng khung.
- Cách kiểm tra: ghép 8–16 khung liền nhau quanh một chỗ đổi đoạn và xem hình có phình dần, có nảy không.
- Chưa chắc: dấu "?" đoạn đầu của bản cũ hiện muộn ~2 giây sau khi đổi đoạn, bản mới cho hiện cùng đạo cụ. Thẻ logo cuối đang tĩnh.

## 10. Ví dụ đã làm
**Tập "Vào nghề" (12/12/2026):** hook "Học event, nhưng lại đi làm truyền thông nội bộ". 19 beat, 227 chữ, 56,7 giây giọng + 1,3 giây thẻ cuối. Mã dựng đầy đủ: `references/vi-du-tap-vao-nghe-build.py`.
