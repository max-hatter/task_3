import argparse
import sys
import os
from src.assembler import parse_asm_file
from src.compiler import compile_program, format_hex_string


def parse_args():
    parser = argparse.ArgumentParser(description="Ассемблер УВМ (Этап 2)")
    parser.add_argument(
        "-i", "--input", required=True, help="Путь к исходному CSV"
    )
    parser.add_argument(
        "-o", "--output", required=True, help="Путь к выходному bin-файлу"
    )
    parser.add_argument(
        "-t", "--test", action="store_true", help="Режим тестирования"
    )
    return parser.parse_args()


def main():
    args = parse_args()
    try:
        program = parse_asm_file(args.input)
        if args.test:
            print("Промежуточное представление")
            for cmd in program:
                print(cmd)
            print()
        binary_code = compile_program(program)
        with open(args.output, "wb") as file:
            file.write(binary_code)
        print(f"Успешно скомпилировано в {args.output}")
        print(f"Размер файла: {os.path.getsize(args.output)} байт")
        if args.test:
            print("\nРезультат ассемблирования")
            print(format_hex_string(binary_code))
    except Exception as e:
        print(f"[ОШИБКА] {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()