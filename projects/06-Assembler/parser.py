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

