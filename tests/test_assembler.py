from src.assembler import parse_asm_file


def test_parse_valid_file(tmp_path):
    file_path = tmp_path / "test.csv"
    file_path.write_text("load_const, 71, 915\n", encoding="utf-8")
    result = parse_asm_file(str(file_path))
    assert len(result) == 1
    assert result[0] == {"opcode": 5, "B": 71, "C": 915}