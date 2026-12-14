# 03 · Đổi trang phục theo ảnh mẫu

Nối ảnh: slot 1 (image 1) = ảnh người; slot 2 (image 2) = ảnh trang phục mẫu.

## Chọn ảnh mẫu

- **Ảnh trang phục trên ma-nơ-canh hoặc trải phẳng: tốt nhất.** Giữ được mặt, dáng và nền của ảnh 1.
- **Ảnh có người mặc:** model lấy luôn mặt người mẫu, có khi lấy cả dáng, túi xách, thậm chí dán cả nền. **Cắt bỏ đầu người mẫu** trước khi nạp thì dùng được (`user-verified`).
- Xóa watermark, chữ trên ảnh mẫu trước khi nạp.

## Khuôn prompt 4 phần (12/12 ca đạt, `user-verified`)

1. **Câu mở:**
   ```text
   Change the clothing of the woman in image 1 into the outfit shown in image 2, fitted to her own body at her real proportions. Her face, hair, earrings, pose, hands and the background stay exactly as in image 1.
   ```
2. **Tả lại ảnh 1 đúng khung:** bối cảnh, góc máy, khung cắt tới đâu, dáng, tay đang làm gì, vật đang cầm, hướng gió.
3. **Nói rõ đồ cũ bị thay hết:**
   ```text
   Her red velvet áo dài … and her yellow satin trousers are completely replaced; nothing red velvet or yellow satin remains.
   ```
4. **Tả bộ mới**, chỉ những phần nằm trong khung:
   - màu, chất liệu, cổ, tay áo, hoa văn;
   - phụ kiện tả bằng hình dạng;
   - vải bay theo hướng gió của ảnh 1.

## Ca khó

- **Bộ đồ khác hẳn dáng gốc** (siêu anh hùng trên người đang ngồi): câu chung làm bộ đồ dán lơ lửng như hình cắt dán. Sửa bằng một trong hai cách:
  - (a) thêm câu tả dáng và **bộ đồ phủ từng phần cơ thể**: "She is still sitting sideways on the stone railing in exactly the same pose… the blue sleeves cover both of her arms down to the wrists, the red skirt sits on the railing, her own bent legs wear the red boots, and the cape falls behind her back over the railing.";
  - (b) bật Magic Prompt. Cách này đạt nhưng có thể bỏ phụ kiện (mất nón).
- **Ảnh 1 cắt ngang đùi:** bỏ hẳn giày, bốt khỏi prompt; thêm "fitted to her own slim body at her real proportions, her head and body at the same scale as in image 1".
- **Giữ vật đang cầm:** ghi rõ "the bouquet of yellow orchids she holds with both hands in front of her waist". Không ghi thì vật dễ mất.
- **Màu mới gần màu cũ:** tắt Snapback (xem `01`).
- Ideogram ưu tiên câu "giữ" hơn câu "đổi". Ghi "giữ vật đang cầm" mà vật đó là cái nón thì nó giữ nón cũ rồi gắn tua vào. Muốn thay nón thì nói thẳng là nón cũ bị thay.

Ví dụ đầy đủ: `assets/outfit-swap-examples.md`.
