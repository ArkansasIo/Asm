"""Reference interpreter for the custom 8-bit ISA."""
from collections import deque
from .isa import BY_CODE
Z,N,C,V=1,2,4,8
class CPUError(RuntimeError): pass
class CPU:
    def __init__(self,memory=None,input_text=""):
        self.mem=bytearray(memory if memory is not None else 65536)
        if len(self.mem)!=65536: raise ValueError("memory must be 64 KiB")
        self.r=[0]*4; self.x=0; self.y=0; self.pc=0x200; self.sp=0x1ff
        self.flags=0; self.halted=False; self.cycles=0
        self.input=deque(ord(c) for c in input_text); self.output=[]; self.interrupts=[]
    @property
    def A(self): return self.r[0]
    @A.setter
    def A(self,v): self.r[0]=v&255
    def f8(self):
        v=self.mem[self.pc]; self.pc=(self.pc+1)&65535; return v
    def f16(self): lo=self.f8(); return lo|(self.f8()<<8)
    def zn(self,v):
        v&=255; self.flags=(self.flags&~(Z|N))|(Z if v==0 else 0)|(N if v&128 else 0)
    def push(self,v): self.mem[self.sp]=v&255; self.sp=(self.sp-1)&65535
    def pop(self): self.sp=(self.sp+1)&65535; return self.mem[self.sp]
    def push16(self,v): self.push(v>>8); self.push(v)
    def pop16(self): lo=self.pop(); return lo|(self.pop()<<8)
    def step(self):
        if self.halted: return
        at=self.pc; code=self.f8()
        if code not in BY_CODE: raise CPUError("illegal opcode 0x{:02X} at 0x{:04X}".format(code,at))
        op=BY_CODE[code][0]
        if op=="NOP": pass
        elif op=="HALT": self.halted=True
        elif op=="LDI":
            r,v=self.f8(),self.f8(); self._reg(r); self.r[r]=v; self.zn(v)
        elif op in ("LDX","LDY"):
            v=self.f16()
            if op=="LDX": self.x=v
            else: self.y=v
        elif op=="LDA": self.A=self.mem[self.f16()]; self.zn(self.A)
        elif op=="STA": self.mem[self.f16()]=self.A
        elif op=="MOV":
            d,s=self.f8(),self.f8(); self._reg(d); self._reg(s); self.r[d]=self.r[s]; self.zn(self.r[d])
        elif op in ("ADD","SUB","AND","OR","XOR","CMP"):
            r=self.f8(); self._reg(r); a,b=self.A,self.r[r]
            if op in ("ADD","SUB"):
                raw=a+b if op=="ADD" else a-b; out=raw&255
                self.flags=(self.flags&~(C|V))|(C if (raw>255 if op=="ADD" else a>=b) else 0)
                if (op=="ADD" and (~(a^b)&(a^out)&128)) or (op=="SUB" and ((a^b)&(a^out)&128)): self.flags|=V
                self.A=out; self.zn(out)
            elif op=="CMP": self.flags=(self.flags&~C)|(C if a>=b else 0); self.zn(a-b)
            else: self.A={"AND":a&b,"OR":a|b,"XOR":a^b}[op]; self.zn(self.A)
        elif op in ("INC","DEC","PUSH","POP"):
            r=self.f8(); self._reg(r)
            if op=="INC": self.r[r]=(self.r[r]+1)&255; self.zn(self.r[r])
            elif op=="DEC": self.r[r]=(self.r[r]-1)&255; self.zn(self.r[r])
            elif op=="PUSH": self.push(self.r[r])
            else: self.r[r]=self.pop(); self.zn(self.r[r])
        elif op in ("JMP","JZ","JNZ","JC","JNC","CALL"):
            target=self.f16()
            take=op in ("JMP","CALL") or (op=="JZ" and self.flags&Z) or (op=="JNZ" and not self.flags&Z) or (op=="JC" and self.flags&C) or (op=="JNC" and not self.flags&C)
            if take:
                if op=="CALL": self.push16(self.pc)
                self.pc=target
        elif op=="RET": self.pc=self.pop16()
        elif op=="IN":
            r,p=self.f8(),self.f8(); self._reg(r)
            self.r[r]=self.input.popleft() if p==0xF1 and self.input else (int(bool(self.input)) if p==0xF2 else 0); self.zn(self.r[r])
        elif op=="OUT":
            p,r=self.f8(),self.f8(); self._reg(r)
            if p==0xF0: self.output.append(self.r[r])
        elif op=="INT": self.interrupts.append(self.f8())
        elif op=="LOAD":
            r,a=self.f8(),self.f16(); self._reg(r); self.r[r]=self.mem[a]; self.zn(self.r[r])
        elif op=="STORE":
            a,r=self.f16(),self.f8(); self._reg(r); self.mem[a]=self.r[r]
        elif op in ("ADDI","SUBI"):
            v=self.f8(); old=self.A; raw=old+(v if op=="ADDI" else -v); self.A=raw
            self.flags=(self.flags&~C)|(C if (raw>255 if op=="ADDI" else old>=v) else 0); self.zn(self.A)
        elif op in ("SHL","SHR"):
            old=self.A; carry=(old>>7)&1 if op=="SHL" else old&1
            self.A=(old<<1)&255 if op=="SHL" else old>>1
            self.flags=(self.flags&~C)|(C if carry else 0); self.zn(self.A)
        elif op=="NOT": self.A=(~self.A)&255; self.zn(self.A)
        self.cycles+=1
    def _reg(self,r):
        if r>3: raise CPUError("invalid register id {}".format(r))
    def run(self,max_steps=100000):
        n=0
        while not self.halted and n<max_steps: self.step(); n+=1
        return n
    def output_text(self): return bytes(self.output).decode("latin1")
    def snapshot(self):
        return {"A":self.r[0],"B":self.r[1],"C":self.r[2],"D":self.r[3],"X":self.x,"Y":self.y,"SP":self.sp,"PC":self.pc,"FLAGS":self.flags,"steps":self.cycles,"halted":self.halted}
