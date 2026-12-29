// Fill.asm
// Blacken screen when a key is pressed.
// Clear screen when no key is pressed.

(LOOP)
    @KBD
    D=M

    @BLACK
    D;JGT

    @WHITE
    0;JMP

(BLACK)
    @color
    M=-1
    @DRAW
    0;JMP

(WHITE)
    @color
    M=0

(DRAW)
    @SCREEN
    D=A
    @address
    M=D

(FILLLOOP)
    @address
    A=M
    M=0

    @color
    D=M
    @address
    A=M
    M=D

    @address
    M=M+1

    D=M
    @KBD
    D=D-A
    @LOOP
    D;JGE

    @FILLLOOP
    0;JMP