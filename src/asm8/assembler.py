"""Two-pass assembler for ASM-8."""
import re
from pathlib import Path
from .isa import OPS,REGS
class AssemblyError(ValueError): pass
def argsplit(s):
    out=[]; cur=""; quote=None
    for c in s:
        if quote:
            cur+=c
            if c==quote: quote=None
        elif c in "'\"": quote=c; cur+=c
        elif c==",": out.append(cur.strip()); cur=""
        else: cur+=c
    if cur.strip(): out.append(cur.strip())
    return out
def num(s,sym):
    t=s.strip()
    if t.startswith("$"): return int(t[1:],16)
    if t.startswith("%"): return int(t[1:],2)
    if t.lower().startswith("0x"): return int(t,16)
    if t.startswith("'") and t.endswith("'"): return ord(bytes(t[1:-1],"utf8").decode("unicode_escape")[0])
    if t.lower() in sym: return sym[t.lower()]
    return int(t,10)
def assemble(source):
    sym={}; rows=[]; pc=0x200
    for ln,raw in enumerate(source.splitlines(),1):
        line=raw.split(";",1)[0].strip()
        if not line: continue
        if ":" in line:
            label,rest=line.split(":",1)
            if not re.fullmatch(r"[A-Za-z_]\w*",label.strip()): raise AssemblyError("line {}: bad label".format(ln))
            key=label.strip().lower()
            if key in sym: raise AssemblyError("line {}: duplicate label".format(ln))
            sym[key]=pc; line=rest.strip()
            if not line: continue
        p=line.split(None,1); op=p[0].upper(); arg=p[1] if len(p)>1 else ""
        if op==".ORG": pc=num(arg,sym); rows.append((ln,op,arg,pc)); continue
        if op==".EQU":
            a=argsplit(arg)
            if len(a)!=2: raise AssemblyError(".equ NAME, VALUE")
            sym[a[0].lower()]=num(a[1],sym); rows.append((ln,op,arg,pc)); continue
        if op in (".BYTE",".WORD"): size=len(argsplit(arg))*(1 if op==".BYTE" else 2)
        elif op==".ASCII": size=len(bytes(arg[1:-1],"utf8").decode("unicode_escape").encode("latin1"))
        elif op==".ZERO": size=num(arg,sym)
        elif op in OPS: size=OPS[op].size
        else: raise AssemblyError("line {}: unknown operation {}".format(ln,op))
        if pc<0 or pc+size>65536: raise AssemblyError("line {}: address out of range".format(ln))
        rows.append((ln,op,arg,pc)); pc+=size
    image=bytearray(65536); listing=[]
    def reg(s):
        if s.strip().upper() not in REGS: raise AssemblyError("invalid register "+s)
        return REGS[s.strip().upper()]
    def w(v):
        if not 0<=v<=65535: raise AssemblyError("16-bit value out of range")
        return [v&255,v>>8]
    for ln,op,arg,addr in rows:
        if op in (".ORG",".EQU"): continue
        a=argsplit(arg)
        try:
            if op==".BYTE": data=[num(x,sym)&255 for x in a]
            elif op==".WORD":
                data=[]
                for x in a: data+=w(num(x,sym))
            elif op==".ASCII": data=list(bytes(arg[1:-1],"utf8").decode("unicode_escape").encode("latin1"))
            elif op==".ZERO": data=[0]*num(arg,sym)
            else:
                spec=OPS[op]; data=[spec.code]; f=spec.form
                if f=="none":
                    if a: raise AssemblyError(op+" takes no operands")
                elif f=="reg_imm": data += [reg(a[0]),num(a[1],sym)&255]
                elif f in ("imm16","addr"): data+=w(num(a[0],sym))
                elif f=="reg_reg": data += [reg(a[0]),reg(a[1])]
                elif f=="reg": data += [reg(a[0])]
                elif f=="reg_port": data += [reg(a[0]),num(a[1],sym)&255]
                elif f=="port_reg": data += [num(a[0],sym)&255,reg(a[1])]
                elif f=="imm8": data += [num(a[0],sym)&255]
                elif f=="reg_addr": data += [reg(a[0])]+w(num(a[1],sym))
                elif f=="addr_reg": data += w(num(a[0],sym))+[reg(a[1])]
                if len(data)!=spec.size: raise AssemblyError("wrong operand count for "+op)
            image[addr:addr+len(data)]=bytes(data)
            listing.append("{:04X}: {:<14} {} {}".format(addr," ".join("{:02X}".format(b) for b in data),op,arg))
        except (ValueError,IndexError) as e: raise AssemblyError("line {}: {}".format(ln,e)) from e
    return bytes(image),sym,"\n".join(listing)+"\n"
def assemble_file(path): return assemble(Path(path).read_text(encoding="utf8"))
