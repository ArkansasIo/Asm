"""Shared opcode definitions."""
from dataclasses import dataclass
REGS={"A":0,"B":1,"C":2,"D":3}
@dataclass(frozen=True)
class Op:
    code:int
    size:int
    form:str
OPS={
"NOP":Op(0,1,"none"),"HALT":Op(1,1,"none"),
"LDI":Op(16,3,"reg_imm"),"LDX":Op(17,3,"imm16"),"LDY":Op(18,3,"imm16"),
"LDA":Op(19,3,"addr"),"STA":Op(20,3,"addr"),"MOV":Op(21,3,"reg_reg"),
"ADD":Op(32,2,"reg"),"SUB":Op(33,2,"reg"),"AND":Op(34,2,"reg"),"OR":Op(35,2,"reg"),"XOR":Op(36,2,"reg"),"CMP":Op(37,2,"reg"),"INC":Op(38,2,"reg"),"DEC":Op(39,2,"reg"),
"JMP":Op(48,3,"addr"),"JZ":Op(49,3,"addr"),"JNZ":Op(50,3,"addr"),"JC":Op(51,3,"addr"),"JNC":Op(52,3,"addr"),"CALL":Op(53,3,"addr"),"RET":Op(54,1,"none"),"PUSH":Op(55,2,"reg"),"POP":Op(56,2,"reg"),
"IN":Op(64,3,"reg_port"),"OUT":Op(65,3,"port_reg"),"INT":Op(66,2,"imm8"),
"LOAD":Op(80,4,"reg_addr"),"STORE":Op(81,4,"addr_reg"),"ADDI":Op(82,2,"imm8"),"SUBI":Op(83,2,"imm8"),"SHL":Op(96,1,"none"),"SHR":Op(97,1,"none"),"NOT":Op(98,1,"none")}
BY_CODE={v.code:(k,v) for k,v in OPS.items()}
