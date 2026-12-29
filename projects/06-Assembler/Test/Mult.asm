// Mult.asm
// Computes R2 = R0 * R1

    @R2
    M=0       // Initialize result

    @R0
    D=M
    @END
    D;JEQ     // If R0 = 0, finish

    @R1
    D=M
    @END
    D;JEQ     // If R1 = 0, finish

    @R1
    D=M
    @COUNT
    M=D       // COUNT = R1

(LOOP)
    @R0
    D=M
    @R2
    M=D+M     // R2 = R2 + R0

    @COUNT
    M=M-1     // COUNT--

    D=M
    @LOOP
    D;JGT     // Repeat while COUNT > 0

(END)
    @END
    0;JMP     // Infinite loop