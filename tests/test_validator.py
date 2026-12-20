from agent_analytic.validator import split_sections, validate

from conftest import REQUEST, make_scenario


def codes(markdown, request=REQUEST):
    return {i.code for i in validate(markdown, request)}


def test_good_scenario_passes():
    assert validate(make_scenario(), REQUEST) == []


def test_missing_section_reported():
    assert "missing-sections" in codes(make_scenario(drop=7))


def test_missing_section_zero_reported():
    assert "missing-sections" in codes(make_scenario(drop=0))


def test_out_of_order_sections_reported():
    md = make_scenario().replace("## 4. MỤC 4", "## 9. MỤC 4", 1)
    assert "section-order" in codes(md)


def test_empty_section_reported():
    md = make_scenario().replace("Nội dung mục 5.", "")
    assert "empty-sections" in codes(md)


def test_request_must_be_quoted():
    md = make_scenario(request="Một yêu cầu hoàn toàn khác với yêu cầu gốc của khách hàng tiệm tóc")
    assert "request-not-quoted" in codes(md)


def test_quote_matching_ignores_line_breaks_and_quote_markers():
    wrapped = REQUEST.replace(", chọn thợ,", ",\n> chọn thợ,")
    md = make_scenario(request=wrapped)
    assert "request-not-quoted" not in codes(md)


def test_labels_required_in_summary():
    md = make_scenario().replace("[INFERRED] Một chi nhánh", "Một chi nhánh").replace("[OPEN] ", "")
    assert {"no-assumption-labels", "no-open-labels"} <= codes(md)


def test_explicit_none_lines_accepted():
    md = make_scenario().replace("[INFERRED] Một chi nhánh", "Không có giả định").replace(
        "[OPEN] Có cần tài khoản khách không?", "Không có câu hỏi mở"
    )
    assert codes(md) == set()


def test_decisions_must_be_table():
    md = make_scenario().replace("| Hạng mục | Quyết định | Nguồn |\n| --- | --- | --- |\n", "")
    assert "decisions-not-table" in codes(md)


def test_phase_zero_rules():
    md = make_scenario().replace("PHASE 0 – REPOSITORY DISCOVERY: tạo design/REPOSITORY-AUDIT.md", "PHASE 1 – Bắt đầu code")
    assert {"no-phase-0", "no-audit-file"} <= codes(md)
    md2 = make_scenario().replace(" / CONFLICT", "")
    assert "no-audit-labels" in codes(md2)


def test_definition_of_done_needs_three_items():
    md = make_scenario().replace("- Không đặt trùng thợ cùng giờ (test)\n- Nhắc lịch gửi trước 24 giờ", "")
    assert "weak-definition-of-done" in codes(md)


def test_status_file_required():
    md = make_scenario().replace("design/IMPLEMENTATION-STATUS.md", "một file nào đó")
    assert "no-status-file" in codes(md)


def test_split_sections_keeps_first_duplicate():
    md = "## 1. A\n\nmột\n\n## 1. B\n\nhai"
    assert split_sections(md) == {1: "một"}
