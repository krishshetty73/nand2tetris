from parser import parser, clean_instruction
from translator import assemble_c_instruction
from symbolHandler import resolve_symbol, first_pass

def assemble_instruction(instruction):
    if instruction.startswith("@"):
        return assemble_a_instruction(instruction)
    else:
        dest,comp,jump = parser(instruction)
        return assemble_c_instruction(dest,comp,jump)


def assemble_a_instruction(instruction,symbol_table,next_variable_address):
    code = instruction[1:]
    if code.isdigit():
        address = int(code)

    else:
        address, next_variable_address = resolve_symbol(code, symbol_table, next_variable_address)

    if address < 0 or address > 32767:
        raise ValueError("A-instruction is out of range!")
    binary = format(address,"015b")
    machine_code = "0"+binary

    return machine_code,next_variable_address


def assemble_program(lines):
    symbol_table = first_pass(lines)
    machine_code = second_pass(lines, symbol_table)
    return machine_code

def assemble_file(input_file):
    with open(input_file,"r") as file:
        lines = file.readlines()

    machine_code = assemble_program(lines)

    return machine_code

def second_pass(lines, symbol_table):
    machine_code = []
    next_variable_address = 16

    for line in lines:
        instruction = clean_instruction(line)

        if instruction == "":
            continue
        if instruction.startswith("(") and instruction.endswith(")"):
            continue
        if instruction.startswith("@"):
            code, next_variable_address = assemble_a_instruction(instruction,symbol_table,next_variable_address)
        else:
            dest, comp, jump = parser(instruction)
            code = assemble_c_instruction(dest, comp, jump)

        machine_code.append(code)
    print("Final Symbol Table:")
    for symbol,address in symbol_table.items():
        print(symbol,address)
    return machine_code

def write_output(output_file, machine_code):
    with open(output_file,"w") as file:
        for instruction in machine_code:
            file.write(instruction+"\n")




if __name__ == "__main__":
    input_file = "../06-Assembler/Test/Max.asm"
    output_file = "Max.hack"
    machine_code = assemble_file(input_file)
    write_output(output_file, machine_code)

    for number, instruction in enumerate(machine_code):
        print(number,instruction)

    print("Assembly complete: "+output_file)

    with open(output_file, "r") as file:
        output_lines = file.readlines()

    print("Total instructions:", len(output_lines))
    print("All instructions are 16 bits:",
        all(len(line.strip()) == 16 for line in output_lines))
    print("All instructions are binary:",
        all(set(line.strip()) <= {"0", "1"} for line in output_lines))