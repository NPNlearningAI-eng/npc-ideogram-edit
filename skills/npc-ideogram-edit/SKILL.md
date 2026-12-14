---
name: npc-ideogram-edit
description: Viết và sửa prompt SỬA ẢNH cho Ideogram 4.6 Dev chạy local trong ComfyUI (template "Ideogram 4.6 Image Edit", node Magic Prompt và Snapback). Thêm vật, đổi màu, đổi trang phục theo ảnh mẫu, đổi chữ trên biển (cả tiếng Việt có dấu), sửa chồng nhiều lượt liên tiếp mà ảnh không xuống cấp. Chọn bật/tắt Magic Prompt và Snapback, chẩn đoán ảnh hỏng (vật nhân đôi, người đầu to thân bé, cắt dán, vật ghép bị sáng, chữ sai dấu). Dùng khi user nhắc tới Ideogram, Ideogram 4.6, sửa ảnh/edit ảnh local, Snapback, Magic Prompt, đổi trang phục, thêm vật vào ảnh, hoặc gửi ảnh Ideogram để sửa prompt.
---

# NPC Ideogram 4.6 Edit

Skill rút từ Ep5 kênh **NPC học dùng AI** (12/2026): khoảng 70 lượt sửa ảnh thật bằng Ideogram 4.6 Dev local, có chuỗi 15 lượt sửa chồng và 12 ca đổi trang phục, đối chiếu với Nano Banana 3 (Google). Trao đổi với user bằng tiếng Việt; prompt viết tiếng Anh; chữ cần hiện trên ảnh giữ nguyên ngôn ngữ gốc, đặt trong ngoặc kép. Skill chỉ soạn prompt và chẩn đoán; user tự chạy trong ComfyUI.

Nhãn chứng cứ: `user-verified` (render đạt, user xác nhận), `observed` (thấy trong ảnh), `inferred` (suy luận), `untested`.

## Đọc gì, khi nào

| Việc | Đọc |
|---|---|
| Cài model, template, node, thông số; Magic Prompt và Snapback làm gì, khi nào bật/tắt | `references/01-setup-magic-snapback.md` |
| Viết prompt thêm vật, đổi màu, đổi đồ, đổi chữ (luật và khuôn) | `references/02-prompt-rules.md` |
| Đổi trang phục theo ảnh mẫu thứ hai | `references/03-outfit-swap.md` |
| Ảnh ra hỏng: tra triệu chứng → nguyên nhân → cách sửa | `references/04-troubleshooting.md` |
| Prompt mẫu đã chạy đạt | `assets/` |
| Soát chữ trên ảnh, đo độ trôi màu qua nhiều lượt | `scripts/` |

## Thiết lập mặc định (user-verified)

**Prompt tự nhiên + Magic Prompt BẬT + Snapback BẬT**, mỗi lượt một thay đổi, ảnh ra lượt trước làm ảnh vào lượt sau.
- Magic Prompt để Ideogram tự viết lại câu lệnh thành dạng cấu trúc (JSON) mà model hiểu tốt nhất. **Câu lệnh tiếng Việt cũng được:** Magic Prompt tự chuyển sang JSON tiếng Anh. Đã thử đổi trang phục 8 ca bằng đúng prompt tiếng Việt viết cho Nano Banana 3, kết quả ngang NB3 (`user-verified`). Muốn kiểm soát từng chi tiết thì vẫn nên viết tiếng Anh theo luật ở `02`.
- Snapback dán lại đúng điểm ảnh gốc ở mọi vùng không sửa, nên sửa chồng 15 lượt mà ảnh không xuống cấp.
- Đổi sang Magic TẮT khi cần giữ đúng từng chữ (vị trí, kích thước, phụ kiện bị bỏ mất). Đổi sang Snapback TẮT khi màu mới gần màu cũ hoặc vật thêm vào cần hòa ánh sáng xung quanh. Chi tiết ở `01`.

## Năm luật quan trọng nhất

1. **Ideogram bám chữ.** Thấy gì trong khung thì tả nấy. Tả thứ nằm ngoài khung (đôi bốt khi ảnh cắt ngang đùi) thì nó thu nhỏ người để nhét vào → đầu to thân bé.
2. **Mốc vị trí phải là vật duy nhất, to, cố định** (bánh sau xe, lan can sắt, xe Vespa). Mốc dễ nhân đôi ("beside his white sneakers") làm mọc thêm một đôi giày.
3. **Vật thêm vào phải có kích thước so với vật có sẵn**: "as tall as the Vespa", "as wide as the back of the car", "its roof just above the Vespa's mirror". Thiếu câu này vật ra rất nhỏ hoặc sai cỡ.
4. **Chỉ tả phần nhìn thấy.** Vật bị che một nửa thì tả nửa còn lộ ("its lower half is hidden behind the Vespa; only the upper half shows") để nó nằm đúng sau vật che.
5. **Ánh sáng lấy từ cảnh**: "lit only by the dim red neon and the distant street light, mostly in shadow, its colors as muted as the rest of the scene", thêm bóng phản chiếu trên nền ướt. Không có câu này, vật ghép sáng như dán vào.

## Quy trình một lượt sửa

1. Xem ảnh gốc: khung cắt tới đâu, vật nào duy nhất để làm mốc, nguồn sáng, vùng nào mờ hậu cảnh.
2. Viết một câu lệnh cho một thay đổi theo khuôn ở `02`: hành động → vị trí theo mốc → kích thước → phần lộ → chất liệu/ánh sáng → câu giữ nguyên.
3. Đề xuất Magic/Snapback (mặc định bật cả hai) và nói lý do nếu đổi.
4. Khi user gửi ảnh ra: phóng to soát chữ bằng `scripts/zoom_crop.py`, đếm từng chữ cái và từng dấu, rồi mới nói đúng/sai. So vật mới với mốc. Sửa một biến mỗi lần: câu prompt, seed, Magic hoặc Snapback.
5. Chữ sai dấu hoặc thừa/thiếu chữ cái: **đổi seed trước**, ép chữ to hơn sau (ép to dễ làm méo chữ).

## Ideogram so với model cloud (Nano Banana 3): nói cho đúng

- **Ideogram + Snapback hơn ở độ giữ ảnh:** qua 15 lượt, vùng không sửa giống y hệt điểm ảnh gốc (PSNR ∞). NB3 tụt đều 41 → 16 dB, xuất hiện sọc, sạn, tự đổi kiểu tóc, ảnh ra nhỏ hơn ảnh gốc.
- **Nhưng đó là công của Snapback, không phải của model.** Đối chứng tắt Snapback: Ideogram vỡ từ lượt 8, nát từ lượt 10 (42 → 18 dB), tệ hơn NB3.
- **NB3 hơn ở hiểu ý và hòa ánh sáng:** tự bố cục, tự hiểu cấu tạo vật. Ideogram cần prompt kỹ (luật 1–5) mới bằng.
- Ideogram chạy được trên card 8 GB (offload RAM), miễn phí, không giới hạn lượt.
