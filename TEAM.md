# Thành viên và phân công · Day 28 Track 3

- Tên nhóm: Nhóm 07
- Mã nhóm (ghi giống hệt trong `TEAM.txt`): NHOM07

| Họ và tên | MSHV | Vai | Phần việc |
| --- | --- | --- | --- |
| Dương Minh Tân (nhóm trưởng) | 202603464 | P5 | CP0: `TEAM.txt`, `gen-data`, `init-report`, 5 dự đoán. CP6: `submission/DEMO_SCRIPT.md`, chạy `submit-check`, nộp bài. Giữ giờ cả buổi, gắn tag `quyloi-d28` và `nop-d28` |
| Lưu Nguyễn Chí Đức | 202603923 | P1 | CP1: `starter/contracts.py` (`check_contract`, `contract_matrix`) cho 5 ranh giới, đối chiếu `docs/BUSINESS_RULES.md`; mỗi ranh giới có ca đúng, ca thiếu và ca độc; viết REPORT mục 2. CP5: `starter/readiness.py` (bắt đầu được sau CP1, phút 55). CP6: quay video dự phòng |
| Nguyễn Như Duy An | 202603783 | P2 | CP2: `starter/full_chain.py` (pass@1, pass^k, CI, chi phí, số lần ghi trùng, vi phạm phê duyệt). CP4: `starter/compare.py` (`paired_table`, `mcnemar_exact_p`); mọi số đều ghi k, n và CI |
| Dương Thị Huệ | 202603430 | P3 | CP3: `starter/attribution.py` (`tag_failure`, `failure_table`, `first_fix`, `failures_by_kind`); viết REPORT mục 4. CP4: đọc lại diff của P4 trước mỗi commit. CP5: điền `submission/READINESS.md` |
| Phan Sỹ Hùng | 202603420 | P4 | CP4: sửa B1–B5 trong `product/*.py` theo thứ tự `first_fix`, mỗi lỗi một commit `CP4: fix B? (<nhãn>)`, chạy lại `python run.py all` sau mỗi lần sửa. Trước CP4: đọc `product/` và `docs/TRACE.md`, cùng P3 đọc trace |

| Mã | Vai | Dẫn chặng | Việc chính |
| --- | --- | --- | --- |
| P1 | Trưởng hợp đồng | CP1 (15–55′) | `starter/contracts.py`; mỗi ranh giới có ca đúng, thiếu, độc |
| P2 | Trưởng đo | CP2, CP4 so cặp | `starter/full_chain.py`, `starter/compare.py`; mọi số có k, n, CI |
| P3 | Trưởng quy lỗi | CP3 (90–125′) | `starter/attribution.py`; bảng nhãn trước/sau, lý do chọn chỗ sửa |
| P4 | Trưởng sửa sản phẩm | CP4 (125–170′) | `product/*.py`; mỗi lỗi một commit, chạy lại `all` sau mỗi lỗi |
| P5 | Trưởng hồ sơ và demo, điều phối | CP0, CP5, CP6 | `starter/readiness.py`, `READINESS.md`, `DEMO_SCRIPT.md`; giữ giờ và tag |

Nhóm 4 người: P2 kiêm P5. Nhóm 3 người: P1 kiêm P3, P2 kiêm P5. Ở CP4, cả nhóm cùng đọc bảng quy lỗi; P4 sửa, một người khác đọc lại diff trước khi commit.

Điền tệp này trước phút 15. Cột MSHV chỉ ghi chữ số: `submit-check` dùng nó để tìm `submission/INDIVIDUAL/<MSHV>.md` của từng người, và chữ số cuối chọn lát cắt phân tích cá nhân.
