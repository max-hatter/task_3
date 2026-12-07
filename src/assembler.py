import csv
import os


OPCODE_LOAD = 5
OPCODE_READ = 3
OPCODE_WRITE = 6
OPCODE_UNARY = 4


def parse_asm_file(filepath: str) -> list[dict]:
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Файл не найден: {filepath}")
    program = []
    with open(filepath, mode="r", encoding="utf-8") as file:
        reader = csv.reader(file)
        for line_num, row in enumerate(reader, start=1):
            if not row or row[0].strip().startswith("#"):
                continue
            command = row[0].strip()
            try:
                if command == "load_const":
                    b, c = int(row[1]), int(row[2])
                    program.append({"opcode": OPCODE_LOAD, "B": b, "C": c})
                elif command == "read_mem":
                    b, c, d = int(row[1]), int(row[2]), int(row[3])
                    program.append(
                        {"opcode": OPCODE_READ, "B": b, "C": c, "D": d}
                    )
                elif command == "write_mem":
                    b, c, d = int(row[1]), int(row[2]), int(row[3])
                    program.append(
                        {"opcode": OPCODE_WRITE, "B": b, "C": c, "D": d}
                    )
                elif command == "unary_bswap":
                    b, c = int(row[1]), int(row[2])
                    program.append({"opcode": OPCODE_UNARY, "B": b, "C": c})
                else:
                    raise ValueError(f"Неизвестная команда: {command}")
            except (IndexError, ValueError) as error:
                raise ValueError(
                    f"Ошибка в строке {line_num}: {error}"
                ) from error
    return program