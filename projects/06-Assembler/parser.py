def parser(instruction):
    dest = None
    comp = None
    jump = None

    if "=" in instruction:
        part = instruction.split("=")
        dest = part[0]
        instruction = part[1]
    if ";" in instruction:
        part = instruction.split(";")
        comp = part[0]
        jump = part[1]
    else:
        comp = instruction
    return dest, comp, jump

def clean_instruction(instruction):

    code = instruction.split("//")
    code = code[0]
    code = code.strip() #code = instruction.split("//")[0].strip()
    return code
