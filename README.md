# npc-ideogram-edit: skill sửa ảnh bằng Ideogram 4.6 Dev (local, ComfyUI)

Skill giúp trợ lý AI (Claude, ChatGPT, Gemini…) **viết prompt sửa ảnh cho Ideogram 4.6 Dev** chạy trên máy bạn: thêm vật, đổi màu, đổi trang phục theo ảnh mẫu, đổi chữ tiếng Việt trên biển, và sửa chồng nhiều lượt mà ảnh không xuống cấp.

Skill rút ra từ Ep5 series AI Local của kênh **NPC học dùng AI**: khoảng 70 lượt sửa ảnh thật, gồm chuỗi 15 lượt sửa chồng và 12 ca đổi trang phục, có đối chiếu với Nano Banana 3 của Google.

## Bạn nhận được gì

- **Thiết lập đã kiểm chứng:** prompt tự nhiên, bật Magic Prompt, bật Snapback. Kèm hướng dẫn khi nào nên tắt từng node.
- **Số đo Snapback:** bật thì vùng không sửa giữ y hệt ảnh gốc qua 15 lượt. Tắt thì ảnh vỡ từ lượt 8–10.
- **Luật viết prompt cho Ideogram:**
  - Tả đúng khung hình.
  - Lấy mốc vị trí là vật duy nhất.
  - Ghi kích thước so với vật có sẵn.
  - Tả phần bị che.
  - Lấy ánh sáng từ cảnh để vật mới hòa vào ảnh.
- **Đổi trang phục:** khuôn prompt 4 phần, cách chọn ảnh mẫu, cách cứu ca "đầu to thân bé" và ca "cắt dán".
- **Chữ tiếng Việt trên ảnh:** biển dọc, sai dấu, thừa chữ cái, và cách soát.
- **Bảng chẩn đoán** 17 lỗi hay gặp.
- **Prompt mẫu:** trọn chuỗi 15 lượt và 4 ca đổi trang phục.
- **Workflow ComfyUI** có công tắc giữ cỡ ảnh gốc / đổi kích thước (xem mục bên dưới).
- **2 script Python:** `zoom_crop.py` phóng to vùng chữ để soát dấu; `drift_psnr.py` đo độ trôi màu qua nhiều lượt.

Trợ lý trao đổi với bạn bằng tiếng Việt, còn prompt cho Ideogram viết bằng tiếng Anh. Chữ cần hiện trên ảnh giữ nguyên tiếng Việt có dấu.

## Workflow ComfyUI kèm theo

`workflows/ideogram-4.6-edit-npc-2-che-do.json` là template "Ideogram 4.6: Image Edit" có thêm **công tắc kích thước ảnh ra**. Workflow dùng node có sẵn trong ComfyUI, trừ một node cần cài thêm gói **rgthree-comfy**: node **Image Comparer (rgthree)**, dùng để so ảnh gốc với ảnh sửa. Lý do không dùng node so ảnh có sẵn của template: node đó chỉ chạy khi bật giao diện Nodes 2.0, mà bật Nodes 2.0 dễ làm hỏng một số custom node khác. Nếu không muốn cài rgthree, xóa node này đi là workflow vẫn chạy bình thường.

- **Tắt (mặc định):** ảnh ra cùng cỡ ảnh gốc, có Snapback. Dùng cho đổi trang phục, thêm vật, đổi màu, đổi chữ, sửa chồng nhiều lượt.
- **Bật:** ảnh ra theo node **Size** (tỉ lệ + megapixel), không qua Snapback. Ví dụ: ảnh nhân vật 2:3 mà muốn ra cảnh 16:9.
- Giữ cỡ gốc mà vẫn muốn tắt Snapback: chọn node Snapback, bấm **Ctrl+B**.

Mở bằng kéo file vào ComfyUI (≥ 0.48). Chọn lại ảnh ở các node Load Image, và kiểm tra tên file model trong các node Loader khớp với máy bạn. File workflow không chứa model.

## Cài đặt: tải ZIP rồi nhờ trợ lý tự cài

Bấm nút xanh **Code → Download ZIP** ở đầu trang này, rồi làm theo phần dành cho trợ lý bạn dùng.

### Claude Code
Bỏ file zip vào thư mục dự án, mở Claude Code tại đó rồi dán:
```
Giải nén file npc-ideogram-edit-main.zip, chép thư mục skills/npc-ideogram-edit vào .claude/skills/ của dự án này (hoặc C:\Users\<tên tôi>\.claude\skills\ nếu tôi muốn dùng mọi nơi). Xong thì kiểm tra bạn đã nhận skill npc-ideogram-edit chưa.
```
Chỉ cài ở **một** chỗ để tránh có hai bản trùng tên.

### claude.ai (web, app)
Giải nén, rồi nén lại riêng thư mục `skills/npc-ideogram-edit` thành `npc-ideogram-edit.zip` (thư mục skill phải nằm ngay gốc file zip). Tải file đó lên ở **Settings → Capabilities → Skills**.

### ChatGPT, Gemini và trợ lý khác
Tải file zip lên khung chat (hoặc vào phần kiến thức của một GPT / Gem / Project), rồi dán:
```
Đây là skill npc-ideogram-edit. Hãy đọc SKILL.md trước, rồi đọc các file trong references/ và assets/ khi cần, theo bảng "Đọc gì, khi nào" trong SKILL.md. Từ giờ, mỗi khi tôi nhờ viết prompt sửa ảnh Ideogram 4.6, hãy làm theo đúng skill này.
```

## Dùng thử

Gửi cho trợ lý ảnh gốc (có thể khoanh vùng muốn sửa) và nói:
```
Viết prompt Ideogram thêm một xe bánh mì ở vỉa hè phía xa, sau xe Vespa, sát hàng rào.
```
Chạy xong, gửi lại ảnh ra cho trợ lý và nói chỗ nào chưa ưng để nó sửa prompt.

## Cần có

- **ComfyUI ≥ 0.48**, dùng template **Ideogram 4.6: Image Edit**.
- Model: tải theo link trong template. Danh sách file ở `references/01-setup-magic-snapback.md`.
- **VRAM:** card 8 GB chạy được bản int8.
- **RAM:** nên có 32 GB.
- **Chỉ cần nếu muốn chạy script:** Python ≥ 3.10 và `pip install pillow numpy`.

## Nên biết trước

- Bản Dev mạnh ở **sửa cục bộ**: thêm vật, đổi màu, đổi đồ, đổi chữ.
- Bản Dev yếu ở **thay cả nền**, xóa hiệu ứng mỏng (như vệt mưa) và đổi kiểu tóc.
- Độ giữ ảnh qua nhiều lượt là **công của node Snapback**, không phải của riêng model.
- Skill chỉ soạn prompt và chẩn đoán lỗi. Bạn tự chạy trong ComfyUI.

## Giấy phép

[CC BY-NC-SA 4.0](LICENSE). Nói dễ hiểu:
- **Miễn phí**, ai cũng dùng và sửa được.
- **Ghi nguồn** "NPC học dùng AI" kèm link repo này khi chia sẻ lại.
- **Không dùng cho mục đích thương mại**: không bán, không đưa vào khóa học, Patreon hay nhóm kín thu phí.
- **Bản sửa phải chia sẻ lại** bằng đúng giấy phép này.

Ảnh bạn làm ra bằng prompt của skill là của bạn. Riêng model Ideogram 4.6 Dev có giấy phép riêng (Ideogram Non-Commercial Model Agreement): được dùng thương mại khi doanh thu năm dưới 1 triệu USD, và không được đem model đi làm dịch vụ cloud. Hãy đọc bản gốc trước khi dùng.
