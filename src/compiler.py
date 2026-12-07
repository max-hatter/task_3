SHIFT_B_LOAD = 3
SHIFT_C_LOAD = 28
SHIFT_B_READ = 3
SHIFT_C_READ = 9
SHIFT_D_READ = 34
SHIFT_B_WRITE = 3
SHIFT_C_WRITE = 28
SHIFT_D_WRITE = 53
SHIFT_B_UNARY = 3
SHIFT_C_UNARY = 28
COMMAND_SIZE_BYTES = 11
OPCODE_LOAD = 5
OPCODE_READ = 3
OPCODE_WRITE = 6
OPCODE_UNARY = 4


def compile_program(program: list[dict]) -> bytes:
    binary_data = bytearray()
    for cmd in program:
        opcode = cmd["opcode"]
        val = opcode
        if opcode == OPCODE_LOAD:
            val |= (cmd["B"] << SHIFT_B_LOAD)
            val |= (cmd["C"] << SHIFT_C_LOAD)
        elif opcode == OPCODE_READ:
            val |= (cmd["B"] << SHIFT_B_READ)
            val |= (cmd["C"] << SHIFT_C_READ)
            val |= (cmd["D"] << SHIFT_D_READ)
        elif opcode == OPCODE_WRITE:
            val |= (cmd["B"] << SHIFT_B_WRITE)
            val |= (cmd["C"] << SHIFT_C_WRITE)
            val |= (cmd["D"] << SHIFT_D_WRITE)
        elif opcode == OPCODE_UNARY:
            val |= (cmd["B"] << SHIFT_B_UNARY)
            val |= (cmd["C"] << SHIFT_C_UNARY)
        cmd_bytes = val.to_bytes(COMMAND_SIZE_BYTES, byteorder="little")
        binary_data.extend(cmd_bytes)
    return bytes(binary_data)


def format_hex_string(binary_data: bytes) -> str:
    hex_array = [f"0x{b:02x}" for b in binary_data]
    return ", ".join(hex_array)