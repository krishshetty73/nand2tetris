## Overview

A Hack Assembler is a program that translates human-readable Hack assembly language into to binary machine code that can be executed by Hack CPU.

This project implements a Hack Assembler in Python as a part of nand2tetris part I course.

## Two-Pass Assembly 

The assembler uses a two-pass approach to handle symbols and generate machine code.

### PASS 1: Symbol Resolution 
- The program is read line by line.
- Predefined symbols are loaded into the symbol table.
- Labels are identified and assigned the ROM address of the next instruction.
- Comments and empty lines are ignored.

### PASS 2: Machine Code Generation
- The program is read again.
- A-instructions and C-instructions are translated into binary.
- Existing symbols are resolved using the symbol table.
- New variables are allocated RAM address starting from address 16.
- The generated instructions are written to a `.hack` file.