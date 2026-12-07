import argparse
import sys
from src.assembler import parse_asm_file


def parse_args():
    parser = argparse.ArgumentParser(description="Ассемблер УВМ (Этап 1)")
    parser.add_argument(
        "-i", "--input", required=True, help="Путь к исходному CSV"
    )
    parser.add_argument(
        "-o", "--output", required=True, help="Путь к выходному файлу (заглушка)"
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
    except Exception as e:
        print(f"[ОШИБКА] {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()