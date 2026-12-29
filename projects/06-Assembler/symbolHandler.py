from parser import clean_instruction
from predefinedSymbolTable import PREDEFINED_SYMBOLS

def first_pass(lines):
    symbol_table = PREDEFINED_SYMBOLS.copy() #dictionary in python stores information as key-value pairs.
    rom_address = 0

    for line in lines:
        instruction = clean_instruction(line)

        if instruction == "":
            continue

        if instruction.startswith("(") and instruction.endswith(")"):
            label = instruction[1:-1]
            symbol_table[label] = rom_address
        else:
            rom_address += 1
    return symbol_table

def resolve_symbol (symbol,symbol_table,next_variable_address):
    if symbol in symbol_table:
        address = symbol_table[symbol]
    else:
        address = next_variable_address
        symbol_table[symbol] = address
        next_variable_address += 1

    return address, next_variable_address