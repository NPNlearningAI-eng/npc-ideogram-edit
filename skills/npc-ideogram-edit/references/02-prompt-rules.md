# 02 · Luật và khuôn viết prompt sửa ảnh

## Ideogram làm tốt / không làm tốt (bản Dev)

| Tốt | Yếu |
|---|---|
| Thêm vật, thêm phụ kiện, đổi màu, đổi chất liệu, đổi trang phục, đổi chữ trên biển/nhãn (tiếng Việt có dấu), đổi đèn | Thay cả nền (hỏng cả khi bật Magic), xóa mưa/hiệu ứng mỏng, đổi kiểu tóc (chỉ được một phần), bố cục không gian phức tạp |

Xóa vật: chỉ làm được khi bật Magic Prompt.

## Khuôn một câu lệnh thêm vật

```text
Add one <vật> <vị trí theo mốc duy nhất>. <Kích thước so với vật có sẵn>. <Phần bị che / phần lộ ra>. <Chất liệu, chi tiết nhận diện>. <Ánh sáng lấy từ cảnh + bóng phản chiếu + độ nét như vùng xung quanh>. Keep <các vật chính> and everything else in the image exactly the same.
```

Ví dụ đã chạy đạt (`user-verified`, thêm xe bánh mì sau Vespa, ở xa):

```text
Add one small Vietnamese bánh mì street cart in the background, on the far sidewalk right against the dark iron railing, directly behind the mint green Vespa and just left of the front of the red car. The cart stands farther away than the Vespa, so it looks smaller: its roof reaches only a little above the Vespa's mirror. Its lower half is hidden behind the Vespa and the hood of the car; only the upper half shows: a glass display case with golden baguettes stacked inside, a small warm yellow bulb hanging under a little roof, and a red sign on top reading "BÁNH MÌ". The cart is slightly out of focus like the rest of the background, wet from the rain, lit by its own warm bulb and the pink neon glow. Keep the Vespa, the red car, the young man, the wet road, the railing and everything else in the image exactly the same.
```

## Luật chi tiết

1. **Tả đúng khung hình.** Chỉ tả phần nằm trong khung. Ảnh cắt ngang đùi mà nhắc đôi bốt → model thu nhỏ người để vẽ được bốt.
2. **Mốc vị trí duy nhất.**
   - Dùng: bánh sau xe, lan can, cột đèn, xe Vespa, chân người.
   - Tránh vật có cặp hoặc dễ lặp (giày, đèn lồng, cửa sổ). Nhắc tới là model dễ vẽ thêm một cái nữa.
   - Hướng theo khung hình: "left side of the frame", "lower left corner". Không dùng tay trái/phải của nhân vật.
3. **Kích thước tương đối.** Mỗi vật mới cần một câu so với vật có sẵn: "as tall as", "as wide as", "its head reaching his knee", "its roof just above the mirror". Muốn vật ở xa thì nói nó xa hơn mốc và **nhỏ hơn** mốc.
4. **Phần bị che.** "Its lower half is hidden behind X; only the upper half shows" đặt vật đúng lớp sâu.
5. **Hòa ánh sáng.** Ghi:
   - nguồn sáng có thật trong cảnh: "lit only by …";
   - độ tối: "mostly in shadow", "colors as muted and dark as the rest of the night scene";
   - viền sáng: "a thin rim of warm light along its back";
   - phản chiếu: "its blurry reflection in the wet road";
   - độ nét: "slightly out of focus like the rest of the background" cho vật ở hậu cảnh.
6. **Đổi thứ có sẵn: nói rõ cái cũ bị thay hết.** "…is completely replaced; nothing red velvet remains". Đổi màu: liệt kê bộ phận đổi và bộ phận giữ ("its chrome bumper, the rain drops and the reflections on the paint stay").
7. **Câu giữ nguyên ở cuối**, liệt kê các vật chính rồi "everything else … exactly the same". Với chuỗi dài, thêm cả không khí: "the rainy neon night, the wet reflective road and the lighting".
8. **Tả vật bằng hình dạng, không chỉ bằng tên.**
   - "Nón quai thao" ra nón lá có tua. "a large flat round hat shaped like a wide shallow drum, sitting level on top of her head" thì ra đúng.
   - Tên riêng tiếng Việt vẫn giữ trong câu, nhưng luôn kèm mô tả hình dạng.
9. **Đổi dáng người** được nếu tả cụ thể tay chân: "holds an open clear umbrella above his head with his right hand raised to the handle; his left hand stays in his pocket".
10. **Chỉ một thay đổi mỗi lượt.** Nhiều thay đổi một lượt thì vật nhỏ bị bỏ.

## Chữ trên ảnh

- Đặt chữ trong ngoặc kép, ghi kiểu chữ và chất liệu: "bold white letters", "glowing pink neon tubes".
- **Gọi tên biển bằng đặc điểm riêng** để model sửa đúng biển: "the tall, narrow vertical neon sign with the glowing blue frame on the building at the upper left".
- Ghi cỡ biển so với vật có sẵn ("as wide as the back of the car"). Biển nhỏ thì chữ nhỏ và dễ sai.
- **Biển dọc:** liệt kê từng chữ cái ("C, then À, then P, then H, then Ê, five letters stacked"). Ghi "two lines" thì model xếp mỗi từ một dòng.
  - **Cho biển co theo số chữ:** "adjust the width of the sign to fit perfectly to five letters".
  - Biển dài hơn số chữ thì Ideogram **lấp chỗ trống bằng chữ thừa**. Đã gặp C-À-P-H-H-Ê khi giữ nguyên biển cũ cao 6 ô chữ. Luật chung: **khung chữ phải vừa với số chữ**, ô hẹp thì chữ bị co hoặc xếp dọc, ô dư thì chữ bị lặp.
  - Luôn đếm số chữ cái khi soát.
- **Sai dấu, thiếu hay thừa chữ: đổi seed trước.** Ép "letters filling the whole sign" làm méo chữ ("CA PHL"). Biển "CÀ PHÊ" cần 5 lần chạy, seed 7 mới đúng.
- Chữ ở hậu cảnh có xóa phông (DOF) thì mờ là tự nhiên. Không cần cố cho nét.
- **Soát:** cắt phóng to vùng chữ (`scripts/zoom_crop.py`), đọc từng chữ cái, từng dấu, rồi mới kết luận.
