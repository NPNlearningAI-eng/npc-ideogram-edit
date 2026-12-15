# 01 · Cài đặt, Magic Prompt và Snapback

## File và phiên bản (kiểm 12/2026, kiểm lại khi có bản mới)

- **ComfyUI ≥ 0.48** (hỗ trợ native từ 09/12/2026). Dùng template **"Ideogram 4.6: Image Edit"** trong Templates của ComfyUI.
- Không nhầm với node API "Ideogram 4.6" (trả phí, gọi lên web). Skill này dành cho bản chạy local.

| File | Thư mục `models/` | Cỡ | Nguồn |
|---|---|---|---|
| `ideogram_4.6_int8_convrot.safetensors` | `diffusion_models` | ~9,6 GB | `ideogram-ai/Ideogram-4.6-dev-Comfy` (gated: đăng nhập Hugging Face, đồng ý giấy phép) |
| `qwen3vl_8b_int8_convrot.safetensors` | `text_encoders` | 9,35 GB | `Comfy-Org/Qwen3-VL` |
| `flux2-vae.safetensors` | `vae` | 0,34 GB | `Comfy-Org/flux2-dev` |
| `qwen3vl_8b_ideogram_4.6_magic_prompt_lora_bf16.safetensors` | `loras` | 0,84 GB | `ideogram-ai/Ideogram-4.6-dev-Comfy` (cần cho Magic Prompt) |

- Card 8/12 GB vẫn chạy bản int8 nhờ dynamic VRAM. Cùng seed thì ảnh ra giống hệt từng điểm ảnh bản 16 GB.
- Cần khoảng **32 GB RAM**, vì model và encoder được giữ trong RAM.
- GGUF cộng đồng (Q4 ~6 GB) có cho máy yếu, nhưng chưa đo.
- Tốc độ đo trên RTX 5070 Ti: khoảng 21–36 s/lượt sửa ảnh 2 MP, lượt đầu 70–100 s vì phải nạp model. Card đời cũ sẽ chậm hơn nhiều.

**Thông số template:**
- Sampler: euler, 12 bước, `Ideogram4Scheduler`, `BasicGuider` (không CFG).
- Cỡ ảnh ra = cỡ ảnh vào.
- Ảnh mẫu thứ hai đi qua `ReferenceMultiLatent` (image0 = ảnh gốc, image1 = ảnh mẫu).
- Cuối chuỗi node là `Ideogram46Snapback`.

**Giấy phép:** Ideogram Non-Commercial Model Agreement.
- Được dùng thương mại (cả model lẫn ảnh làm ra) khi tổng doanh thu năm dưới 1 triệu USD.
- Cấm đem model đi làm dịch vụ cloud hay API cho người khác dùng.
- Đọc bản gốc trước khi dùng.

**Workflow kèm repo** (`workflows/ideogram-4.6-edit-npc-2-che-do.json`, `user-verified`): template trên, thêm một công tắc Boolean "ĐỔI KÍCH THƯỚC ẢNH RA" điều khiển 4 node If/Else Switch (node core, chỉ chạy nhánh được chọn).
- **Latent vào sampler:** `empty_latent` của Reference Multi Latent (cỡ ảnh gốc), hoặc Empty Flux 2 Latent theo node Size.
- **Width/height cho Ideogram4Scheduler và Magic Prompt:** lấy từ Get Image Size, hoặc từ Resolution Selector. Scheduler phải nhận đúng kích thước của latent.
- **Ảnh ra:** qua Snapback, hoặc lấy thẳng từ VAE Decode. Snapback cần ảnh ra cùng cỡ ảnh gốc, nên khi đổi kích thước thì phải bỏ Snapback.

Giữ cỡ gốc mà tắt Snapback: bypass node Snapback (Ctrl+B).

## Magic Prompt

- **Là gì:** node `Ideogram46MagicPrompt`, dùng chính Qwen3-VL + LoRA để viết lại câu lệnh của bạn thành JSON `instruction_caption` (thay gì, giữ gì, đổi style gì). Node có nhìn ảnh gốc. Thêm khoảng 5–8 s mỗi lượt.
- **Bật khi** (mặc định, `user-verified`):
  - Viết prompt tự nhiên, muốn Ideogram tự cấu trúc lại.
  - Câu lệnh chung chung mà model dán nguyên khối (ca "cắt dán"): bật Magic là tự khớp đồ theo dáng.
  - Xóa vật: chỉ bản Magic xóa được (xóa tháp đạt, bản tắt thì không làm).
- **Tắt khi:**
  - Prompt đã viết rất kỹ (vị trí, kích thước, từng phụ kiện) và Magic làm rơi chi tiết. Ví dụ đã gặp: Magic bỏ mất nón lá; thêm quần tất đỏ không ai yêu cầu.
  - Cần so sánh chính xác hai câu lệnh.
- Hai chế độ thường cho kết quả gần nhau. Khi một bên hỏng, thử bên kia trước khi viết lại prompt.

## Snapback

- **Là gì:** sau khi sửa, node so ảnh mới với ảnh gốc. Điểm ảnh nào đổi ít hơn ngưỡng (sau khi làm mờ) thì chép lại nguyên điểm ảnh gốc.
- **Thông số template:** threshold 15, blur 8, feather 60, shade_match bật.
- **Vì sao quan trọng (`user-verified`, chuỗi 15 lượt):**

| Lượt | 1 | 5 | 8 | 10 | 13 | 15 |
|---|---|---|---|---|---|---|
| Snapback BẬT (PSNR vùng không sửa) | ∞ | ∞ | ∞ | ∞ | ∞ | 59 dB |
| Snapback TẮT | 42 | 29 | 24 | 22 | 19 | 18 dB |

  - Khi tắt: màu đậm và gắt dần từ lượt 4–6, nhiễu màu từ lượt 8, mặt nát từ lượt 10.
  - Khi bật: lỗi VAE chỉ nằm ở vùng được sửa, không cộng dồn.
  - **Sửa chồng nhiều lượt thì luôn bật.**
- **Tắt (hoặc hạ threshold) khi:**
  - **Màu mới gần màu cũ.** Hồng nhạt → kem thì độ đổi dưới ngưỡng, Snapback trả lại hoa thêu hồng cũ lên quần mới.
  - **Thêm chữ hoặc nét mảnh sáng trên nền sáng.** Chữ trắng trên trời bị xóa đứt nét.
  - **Vật thêm vào cần hòa ánh sáng xung quanh** (bóng đổ, ánh hắt lên nền). Snapback trả nền gốc quanh vật nên vật trông như dán. Thử tắt Snapback **cho riêng lượt đó**: một lượt gần như không trôi màu.
- Snapback không phải nguyên nhân của lỗi cắt dán hay sai dáng (đã đối chứng). Đừng tắt nó để sửa lỗi bố cục.

## Nối chuỗi nhiều lượt

- Lấy ảnh ra của lượt trước làm ảnh gốc lượt sau. Mỗi lượt một thay đổi.
- Mỗi lượt có thể đổi seed, Magic, Snapback riêng (ví dụ lượt chữ đổi seed 7, lượt thêm vật tắt Snapback).
- Lưu mọi bản chạy, đặt tên theo lượt (`10.png`, `10_b.png`) để chọn bản đẹp nhất (cherry pick).
