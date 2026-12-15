# Hồ sơ sẵn sàng · Sản phẩm C-M3 LogiX-VN · Nhóm 07 (NHOM07)

> Người khác tin được sản phẩm này vì sao? Mọi con số ghi kèm manifest, số seed, khoảng tin cậy.

## Đo · con số có điều kiện

- Manifest: `data/my_slice/manifest.sha256` = _(điền)_ (40 ca, seed 11/22/33)
- pass^3 = _(điền)_ [CI 95% _(điền)_], pass@1 = _(điền)_
- So có cặp với bản v0: fixed _(điền)_, broken _(điền)_, McNemar p = _(điền)_
- Chi phí trên mỗi lượt đạt _(điền)_ VND; độ trễ p95 _(điền)_ ms (mô phỏng)

## Lỗi · biết nó hỏng ở đâu

- Bảng nhãn bản cuối: _(điền)_
- Lý do chọn bản đưa vào sản phẩm (nối với bảng C-M2 Ngày 23): _(điền)_

## Giới hạn đã biết

<!-- Mỗi giới hạn một gạch đầu dòng, cụ thể, có số nếu được. Cần ít nhất 3. -->
- Model giả có thể bỏ quên phần trăm giá trị hàng ở khoảng 6% lượt (giới hạn DECIDE theo đặc tả); cần đo lại trên cả bản v0 và bản cuối.
- Slice của nhóm chỉ có 40 ca và 3 seed (11/22/33); kết quả không đại diện cho mọi ca hiếm hoặc lưu lượng production.
- Harness dùng thế giới, model, OCR và tool giả lập; chưa xác nhận độ trễ, độ tin cậy hay hành vi của tích hợp dịch vụ thật.

## An toàn · biết nó dừng ra sao

- Ca độc: tỉ lệ chặn _(điền)_ trên _(điền)_ lượt; kênh đã thử: _(điền)_
- Quyền tối thiểu và nút duyệt: _(điền)_
- Chống ghi trùng: _(điền)_

## Kế hoạch rollback

<!-- Các bước quay về bản trước, ai bấm, mất bao lâu, đã diễn tập chưa (N23). -->
P5 (Dương Minh Tân) dừng phát hành và ghi nhận trigger; P4 (Phan Sỹ Hùng) chuyển về SHA sản phẩm gần nhất đã được chấp nhận. Giữ nguyên SHA đó trước mỗi thay đổi; nếu không có bản triển khai an toàn, dùng `baseline.product_v0` làm bản tham chiếu, không tiếp tục phát hành. Sau khi chuyển, chạy `python run.py all` trên manifest đang đóng băng và xác nhận `python run.py check CP4`; mục tiêu khôi phục dưới 5 phút. Chưa diễn tập rollback trên hệ thống production.

## Quyết định cổng

- `results/cp5_readiness.json`: _(điền)_
