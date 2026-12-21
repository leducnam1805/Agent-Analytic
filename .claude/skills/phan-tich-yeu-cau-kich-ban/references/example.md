# Ví dụ mẫu: tiệm tóc đặt lịch

Ví dụ này cho thấy mức cụ thể cần đạt. Đây không phải nội dung để chép sang dự án khác.

## Yêu cầu gốc

> Tiệm tóc của tôi muốn khách đặt lịch online, chọn thợ, nhận nhắc lịch qua Zalo.

## Kết quả phân tích (bước 2–4)

| Hạng mục | Kết quả |
| --- | --- |
| Loại dự án | Web đặt lịch, không có AI, độ phức tạp M |
| Actor | Khách, thợ, chủ tiệm |
| Lõi tất định | Tính khung giờ trống theo ca thợ; chặn đặt trùng cùng thợ cùng giờ |
| Rủi ro | Số điện thoại khách là dữ liệu cá nhân; nhắc lịch qua Zalo cần tài khoản Zalo OA |
| Khoảng trống | Chưa rõ tài khoản khách, chính sách hủy, số chi nhánh, tiệm đã có Zalo OA chưa |

## Câu hỏi làm rõ (bước 5)

1. Khách có cần tạo tài khoản không? Mặc định: không, chỉ nhập tên và số điện thoại.
2. Khách được hủy lịch trước bao lâu? Mặc định: trước 2 giờ.
3. Tiệm có mấy chi nhánh? Mặc định: một.
4. Tiệm đã có Zalo Official Account chưa? Không có mặc định, vì cần tiệm tự đăng ký.

## Trích đoạn kịch bản

```markdown
## 0. TÓM TẮT PHÂN TÍCH
> Tiệm tóc của tôi muốn khách đặt lịch online, chọn thợ, nhận nhắc lịch qua Zalo.

- Web đặt lịch, không có AI, độ phức tạp M. Rủi ro: dữ liệu cá nhân, phụ thuộc Zalo OA.
- [INFERRED] Khách không cần tài khoản, xác thực bằng số điện thoại.
- [INFERRED] Một chi nhánh, múi giờ Asia/Ho_Chi_Minh.
- [OPEN] Tiệm đã có Zalo Official Account chưa? Chưa có thì nhắc lịch qua SMS hoặc tạm tắt.

## 3. CÁC QUYẾT ĐỊNH ĐÃ CHỐT
| Hạng mục | Quyết định | Nguồn |
| --- | --- | --- |
| Kênh nhắc lịch | Zalo | Khách nêu |
| Hủy lịch | Trước 2 giờ | Khách nêu (trả lời câu 2) |
| Backend | Python FastAPI | [INFERRED] |
| Database | PostgreSQL | [INFERRED] |

## 5. LÕI NGHIỆP VỤ TẤT ĐỊNH
Module `slot_engine`, không dùng LLM:
- Slot 15 phút, sinh từ ca làm của thợ trừ lịch đã đặt và giờ nghỉ.
- Ràng buộc DB: UNIQUE(staff_id, start_at) và kiểm tra chồng lấn trong transaction.

| Trường hợp | Kết quả mong đợi |
| --- | --- |
| Thợ nghỉ cả ngày | Không trả slot nào |
| Hai lịch chạm mép giờ (10:00–10:30 và 10:30–11:00) | Hợp lệ |
| Hai request cùng slot gần như đồng thời | Chỉ một thành công, request kia nhận lỗi SLOT_TAKEN |

## 14. TIÊU CHÍ HOÀN THÀNH
- Khách đặt được lịch trên điện thoại trong không quá 4 bước.
- Integration test chứng minh không đặt trùng được cùng thợ cùng giờ.
- Nhắc lịch gửi trước 24 giờ (test với đồng hồ giả lập).
- Xóa được dữ liệu khách theo yêu cầu trong vòng 30 ngày.
```
