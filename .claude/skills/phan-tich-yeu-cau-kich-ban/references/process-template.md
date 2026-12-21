# Template quy trình phát triển phần mềm

Dùng khi đầu vào là tài liệu yêu cầu (REQ, spec, SRS, RFP) của khách hàng. Kết quả là file `output/PROCESS-<slug>.md`: quy trình phát triển từ lúc nhận REQ đến bảo trì, gắn với chính các yêu cầu trong tài liệu, không phải lý thuyết chung.

Phần trong ngoặc là hướng dẫn điền, không chép vào tài liệu. Giữ đủ 11 tiêu đề cấp 2 từ `## 0.` đến `## 10.`.

---

# QUY TRÌNH PHÁT TRIỂN – <TÊN DỰ ÁN> – V<x.y>

## 0. TÓM TẮT
- Tài liệu nguồn: tên file, phiên bản, ngày (nếu có).
- Phạm vi trong một đoạn: hệ thống làm gì, cho ai.
- Số yêu cầu đã tách: bao nhiêu FR, NFR, ràng buộc; bao nhiêu yêu cầu có vấn đề.
- Mô hình phát triển đề xuất và lý do trong một câu. (Mặc định: Scrum, sprint 2 tuần, khi phạm vi còn thay đổi. Waterfall hoặc giai đoạn cố định khi hợp đồng trọn gói và spec đã chốt. Ghi [INFERRED] nếu khách không nêu.)
- Giả định: mỗi dòng bắt đầu bằng [INFERRED].
- Câu hỏi còn mở: mỗi dòng bắt đầu bằng [OPEN], trỏ tới Q-ID ở mục 2.

## 1. DANH SÁCH YÊU CẦU ĐÃ CHUẨN HÓA
Bảng: | REQ-ID | Loại | Mô tả (một yêu cầu một dòng) | Nguồn | Ưu tiên | Tiêu chí chấp nhận | Vấn đề |
- REQ-ID: FR-01, FR-02... cho chức năng; NFR-01... cho phi chức năng; CON-01... cho ràng buộc (công nghệ, pháp lý, thời hạn, ngân sách).
- Nguồn: mục hoặc trang trong tài liệu gốc, để truy ngược.
- Ưu tiên: MoSCoW (Must, Should, Could, Won't). Chỉ ghi khi spec nêu hoặc suy ra có căn cứ; còn lại ghi [INFERRED].
- Tiêu chí chấp nhận: kiểm thử được. Spec không nêu thì đề xuất và ghi [INFERRED].
- Vấn đề: trỏ tới Q-ID ở mục 2 nếu yêu cầu mơ hồ, thiếu hoặc mâu thuẫn.

## 2. VẤN ĐỀ TRONG SPEC VÀ CÂU HỎI GỬI KHÁCH
Bảng: | Q-ID | Loại (mơ hồ, thiếu, mâu thuẫn, không khả thi) | Yêu cầu liên quan | Mô tả | Câu hỏi gửi khách | Phương án mặc định | Ảnh hưởng nếu không trả lời |
Sắp theo mức ảnh hưởng. Đây là danh sách Q&A gửi khách ở giai đoạn 2; khác với tối đa 5 câu hỏi nhanh ở bước làm rõ của skill.

## 3. MÔ HÌNH VÀ LỘ TRÌNH
- Các giai đoạn theo thứ tự, giai đoạn nào chạy song song, và cổng kiểm soát (gate) giữa các giai đoạn.
- Thời lượng ghi tương đối (Tuần 1–2, Sprint 1...). Chỉ ghi ngày cụ thể nếu spec có hạn chót; nếu thời hạn của spec không khả thi so với phạm vi, nói rõ ở mục 8.
- Không bịa số ngày công hay chi phí. Ước lượng chỉ ghi tương đối (S, M, L) và nói rằng cần đội phát triển ước lượng lại ở giai đoạn 5.

## 4. CHI TIẾT TỪNG GIAI ĐOẠN
Mỗi giai đoạn một tiểu mục `### GĐ<n>. <Tên>` với bảng hai cột:

| Hạng mục | Nội dung |
| --- | --- |
| Mục tiêu | |
| Hoạt động | (việc cụ thể cho dự án này, nhắc REQ-ID khi liên quan) |
| Vai trò | (ai chịu trách nhiệm, ai tham gia) |
| Đầu vào | |
| Đầu ra | (tên tài liệu hoặc artefact cụ thể) |
| Cổng hoàn thành | (điều kiện đo được để sang giai đoạn sau, và ai duyệt) |

Mười giai đoạn chuẩn. Bỏ hoặc gộp giai đoạn chỉ khi có lý do, và ghi lý do.

1. **Tiếp nhận và phân tích REQ.** Đọc spec, tách REQ-ID, phân loại, đánh giá chất lượng từng yêu cầu. Đầu ra: danh sách yêu cầu (mục 1), danh sách vấn đề (mục 2).
2. **Làm rõ và chốt phạm vi.** Gửi Q&A, họp làm rõ, chốt phạm vi MVP và phần để sau. Đầu ra: biên bản Q&A, danh sách yêu cầu đã chốt, phạm vi được khách xác nhận bằng văn bản.
3. **Đặc tả.** Viết SRS, use case hoặc user story kèm tiêu chí chấp nhận, quy tắc nghiệp vụ, wireframe các màn hình chính. Đầu ra: SRS, backlog user story, wireframe.
4. **Thiết kế.** Kiến trúc, mô hình dữ liệu (ERD), API, thiết kế UI/UX, bảo mật và phân quyền, phương án tích hợp với hệ thống bên ngoài. Ghi ADR cho quyết định lớn. Đầu ra: tài liệu kiến trúc, ERD, đặc tả API, thiết kế UI.
5. **Lập kế hoạch.** Chia việc (WBS), ước lượng, xếp sprint hoặc mốc, phân công, kế hoạch kiểm thử, kế hoạch rủi ro. Đầu ra: kế hoạch dự án, backlog đã ước lượng, test plan.
6. **Phát triển.** Theo sprint hoặc mốc: dựng repository và CI, code theo user story, code review, unit test, demo cuối sprint. Đầu ra: mã nguồn, bản build mỗi sprint, kết quả CI.
7. **Kiểm thử.** Unit, integration, system, kiểm thử phi chức năng (hiệu năng, bảo mật theo NFR), UAT với khách. Đầu ra: test case, báo cáo lỗi, báo cáo kiểm thử, biên bản UAT.
8. **Triển khai.** Chuẩn bị môi trường, migrate dữ liệu, checklist go-live, phương án rollback, giám sát sau go-live. Đầu ra: hướng dẫn triển khai, biên bản go-live.
9. **Bàn giao và đào tạo.** Bàn giao mã nguồn, tài liệu, tài khoản; đào tạo người dùng và quản trị. Đầu ra: bộ tài liệu bàn giao, biên bản nghiệm thu.
10. **Bảo hành và bảo trì.** Thời gian bảo hành, quy trình tiếp nhận lỗi, mức độ ưu tiên và thời gian phản hồi, quy trình yêu cầu thay đổi. Đầu ra: quy trình hỗ trợ, nhật ký thay đổi.

## 5. MA TRẬN TRUY VẾT YÊU CẦU
Bảng: | REQ-ID | User story / Use case | Thành phần thiết kế | Test case | Trạng thái |
Điền sẵn cột REQ-ID cho mọi yêu cầu Must và Should; các cột sau ghi tên dự kiến (ví dụ US-03, module `inventory`, TC-FR-03-01) để đội điền tiếp. Mục đích: không yêu cầu nào bị bỏ sót khi kiểm thử và nghiệm thu.

## 6. VAI TRÒ VÀ TRÁCH NHIỆM
Bảng RACI: hàng là giai đoạn hoặc đầu ra chính, cột là vai trò (Khách hàng, PM, BA, Kiến trúc sư, Dev, QA, DevOps). Chỉ dùng vai trò dự án thực sự cần. Nếu một người kiêm nhiều vai, ghi chú.

## 7. QUẢN LÝ THAY ĐỔI YÊU CẦU
Quy trình khi khách đổi hoặc thêm yêu cầu sau khi chốt phạm vi: tiếp nhận, đánh giá ảnh hưởng (phạm vi, thời gian, chi phí), duyệt, cập nhật REQ-ID và ma trận truy vết. Ghi ai được duyệt.

## 8. RỦI RO VÀ GIẢM THIỂU
Bảng: | Rủi ro | Nguồn (REQ-ID hoặc Q-ID) | Khả năng | Ảnh hưởng | Biện pháp |
Luôn xét: yêu cầu mơ hồ, thời hạn không khả thi, phụ thuộc bên thứ ba, dữ liệu cá nhân và pháp lý, chất lượng dữ liệu khi migrate, NFR khó đạt.

## 9. DANH SÁCH TÀI LIỆU BÀN GIAO
Bảng: | Tài liệu | Giai đoạn tạo ra | Người duyệt |

## 10. BƯỚC TIẾP THEO
- Việc cần làm ngay (thường là gửi danh sách Q&A ở mục 2).
- Trỏ tới `output/SCENARIO-<slug>.md`: kịch bản cho coding agent thực hiện giai đoạn 3–8.
