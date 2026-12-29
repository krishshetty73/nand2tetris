from CInstructionTables import comp_table, dest_table, jump_table

def assemble_c_instruction(dest, comp, jump):

    if dest is None:
        dest = "null"

    if jump is None:
        jump = "null" 

    comp_bits = comp_table[comp]
    dest_bits = dest_table[dest]
    jump_bits = jump_table[jump]

    machine_code = "111"+comp_bits+dest_bits+jump_bits

    return machine_code
if __name__ == "__main__":  
    print(assemble_c_instruction("DM", "D+1", "JGT"))
    print(assemble_c_instruction("D", "M", None))
    print(assemble_c_instruction(None, "0", "JMP"))