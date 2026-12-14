# 04 · Bảng chẩn đoán

| Triệu chứng | Nguyên nhân hay gặp | Sửa |
|---|---|---|
| Mọc thêm một vật giống vật làm mốc (đôi giày thứ hai) | Prompt nhắc tên vật dễ nhân đôi để chỉ vị trí | Bỏ tên đó, lấy mốc là vật to, duy nhất (bánh xe, lan can) |
| Vật mới quá nhỏ, ở xa, mờ | Thiếu câu kích thước | "as tall as the Vespa", "as wide as the back of the car" |
| Vật mới ra tiền cảnh trong khi muốn ở xa | Chỉ ghi vị trí, không ghi lớp sâu | "farther away than X, so it looks smaller", "its lower half hidden behind X" |
| Vật ghép sáng như dán vào cảnh tối | Không tả ánh sáng; Snapback giữ nền gốc quanh vật | "lit only by…, mostly in shadow, muted colors", thêm phản chiếu; vẫn sáng thì tắt Snapback lượt đó |
| Người đầu to thân bé | Tả bộ phận ngoài khung (bốt, giày) | Tả đúng khung; "same scale as in image 1" |
| Bộ đồ dán lơ lửng, lòi đồ cũ | Câu chung "wear the outfit in image 2" | Tả dáng + đồ phủ từng phần cơ thể, hoặc bật Magic |
| Mặt hoặc dáng biến thành người mẫu | Ảnh mẫu có người mặc | Dùng ma-nơ-canh, hoặc cắt bỏ đầu người mẫu |
| Ảnh ra gần như không đổi | Thay đổi quá nhỏ hoặc trùng màu (dưới ngưỡng Snapback); hoặc việc model không làm được | Tắt Snapback để xem bản gốc của model; bật Magic; đổi cách nói |
| Hoa văn hoặc màu cũ quay lại trên đồ mới | Màu mới gần màu cũ, Snapback chép lại | Tắt Snapback |
| Chữ trắng mảnh trên nền sáng bị đứt | Snapback xóa nét mảnh | Tắt Snapback hoặc hạ threshold |
| Thừa chữ cái (C-À-P-H-H-Ê) | Biển dài hơn số chữ, model lấp chỗ trống | "adjust the width of the sign to fit perfectly to N letters" |
| Sai dấu, thiếu chữ cái | Seed; biển nhỏ; chữ ở vùng xóa phông | Đổi seed trước; ghi cỡ biển; biển dọc thì liệt kê từng chữ cái và đếm khi soát |
| Chữ méo ("CA PHL") | Ép "fill the whole sign" | Bỏ câu ép, đổi seed |
| Biển dọc ra mỗi từ một dòng | Ghi "two lines" | Liệt kê từng chữ cái, "stacked in a single column" |
| Phụ kiện bị bỏ mất (nón) | Magic Prompt viết lại và bỏ chi tiết | Tắt Magic, giữ prompt kỹ |
| Thay nền, xóa mưa, đổi tóc không ăn | Giới hạn của bản Dev | Xóa vật thì bật Magic; thay nền thì dùng model khác |
| Ảnh trôi màu, sạn, nhiễu sau nhiều lượt | Snapback đang tắt | Bật Snapback cho chuỗi dài |

Đổi một biến mỗi lần (prompt, seed, Magic hoặc Snapback) và ghi số lần chạy để biết cái gì có tác dụng.
