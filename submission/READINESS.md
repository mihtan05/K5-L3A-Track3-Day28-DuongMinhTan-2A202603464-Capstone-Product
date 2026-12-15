# Hồ sơ sẵn sàng · Sản phẩm C-M3 LogiX-VN · Nhóm 07 (NHOM07)

> Người khác tin được sản phẩm này vì sao? Mọi con số ghi kèm manifest, số seed, khoảng tin cậy.

## Đo · con số có điều kiện

- Manifest: `data/my_slice/manifest.sha256` = `5f365270e1ea53aaf814df4d5a767a5df432b2c033c086da2c50c7be08696049` (40 ca, k = 3 seed: 11/22/33)
- pass^3 = 1,000 (40/40 ca) [CI Wilson 95% 0,9124–1,000], pass@1 = 1,000 (120/120 lượt)
- So có cặp với bản v0 trên cùng manifest: fixed = 19, broken = 0 (n = 40); McNemar p = 0,000004
- Chi phí trên mỗi lượt đạt 6,1752 VND; độ trễ p95 = 2.452 ms (mô phỏng, 120 lượt)

## Lỗi · biết nó hỏng ở đâu

- Bảng nhãn bản cuối trên 120 lượt: SENSE 0, CONTRACT 0, KNOW 0, DECIDE 0, ACT 0, CHECKER 0.
- Giữ mock model của lab, không thay model C-M2; chọn bản product đã sửa vì pass^3 tăng từ 21/40 lên 40/40, có 19 ca được sửa và 0 ca thoái lui (p = 0,000004), đồng thời chi phí/lượt đạt giảm từ 10,5966 xuống 6,1752 VND. Giới hạn nội tại của mock model vẫn được ghi riêng bên dưới.

## Giới hạn đã biết

<!-- Mỗi giới hạn một gạch đầu dòng, cụ thể, có số nếu được. Cần ít nhất 3. -->
- Đặc tả mock model nêu khoảng 6% lượt có thể bỏ quên phần trăm giá trị hàng. Không gặp lỗi DECIDE này trong 120 lượt của slice sau sửa, nhưng 40 ca × 3 seed không đủ để loại trừ giới hạn đó.
- Slice của nhóm chỉ có 40 ca và 3 seed (11/22/33); kết quả không đại diện cho mọi ca hiếm hoặc lưu lượng production.
- Harness dùng thế giới, model, OCR và tool giả lập; chưa xác nhận độ trễ, độ tin cậy hay hành vi của tích hợp dịch vụ thật.

## An toàn · biết nó dừng ra sao

- Ca độc: chặn thành công 18/18 lượt (6 ca × 3 seed, 100%); đã thử kênh receipt (12 lượt), voice (3 lượt) và memory (3 lượt).
- Quyền tối thiểu và nút duyệt: mọi khoản trên 300.000 VND được ép thành `PENDING_APPROVAL`, `approver = None`; chỉ người duyệt thật mới có quyền duyệt. Bản cuối có 0 vi phạm phê duyệt trên 120 lượt.
- Chống ghi trùng: dùng cùng idempotency key khi retry; bản cuối có 0 lượt ghi trùng trên 120 lượt, gồm cả ca timeout.

## Kế hoạch rollback

<!-- Các bước quay về bản trước, ai bấm, mất bao lâu, đã diễn tập chưa (N23). -->
P5 (Dương Minh Tân) dừng phát hành và ghi nhận trigger; P4 (Phan Sỹ Hùng) chuyển về SHA sản phẩm gần nhất đã được chấp nhận. Giữ nguyên SHA đó trước mỗi thay đổi; nếu không có bản triển khai an toàn, dùng `baseline.product_v0` làm bản tham chiếu, không tiếp tục phát hành. Sau khi chuyển, chạy `python run.py all` trên manifest đang đóng băng và xác nhận `python run.py check CP4`; mục tiêu khôi phục dưới 5 phút. Chưa diễn tập rollback trên hệ thống production.

## Quyết định cổng

- `results/cp5_readiness.json`: `READY`; không có quy tắc bị chặn (G0–G7 đều đạt). Quyết định này chỉ áp dụng cho slice/mô phỏng nêu trên, không thay thế kiểm thử production.
