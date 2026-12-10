import argparse
from pathlib import Path
from .assembler import assemble_file
from .cpu import CPU
def load(path):
    raw=Path(path).read_bytes()
    if len(raw)>65536: raise SystemExit("binary exceeds 64 KiB")
    mem=bytearray(65536); mem[:len(raw)]=raw; return mem
def main():
    p=argparse.ArgumentParser(prog="asm8"); s=p.add_subparsers(dest="cmd",required=True)
    a=s.add_parser("asm"); a.add_argument("source"); a.add_argument("-o","--output",default="build/program.bin"); a.add_argument("--listing"); a.add_argument("--symbols",action="store_true")
    r=s.add_parser("run"); r.add_argument("image"); r.add_argument("--steps",type=int,default=100000); r.add_argument("--entry",type=lambda x:int(x,0)); r.add_argument("--input",default="")
    d=s.add_parser("debug"); d.add_argument("image"); d.add_argument("--steps",type=int,default=100000); d.add_argument("--entry",type=lambda x:int(x,0))
    x=p.parse_args()
    if x.cmd=="asm":
        image,symbols,listing=assemble_file(x.source); Path(x.output).parent.mkdir(parents=True,exist_ok=True); Path(x.output).write_bytes(image)
        if x.listing: Path(x.listing).write_text(listing)
        print("Assembled {} ({} symbols)".format(x.output,len(symbols)))
        if x.symbols:
            for k,v in sorted(symbols.items()): print("{} = 0x{:04X}".format(k,v))
    else:
        cpu=CPU(load(x.image)); cpu.pc=x.entry if x.entry is not None else 0x200
        if x.cmd=="run":
            n=cpu.run(x.steps); print(cpu.output_text(),end="")
            if not cpu.halted: print("\n[step limit reached: {}]".format(n))
            print("\n[CPU] {}".format(cpu.snapshot()))
        else:
            print("Debugger: s step | c continue | r registers | m ADDRESS [COUNT] | q quit")
            while True:
                try: parts=input("asm8> ").split()
                except EOFError: break
                if not parts: continue
                if parts[0] in ("q","quit"): break
                if parts[0] in ("r","regs"): print(cpu.snapshot())
                elif parts[0] in ("s","step"):
                    if not cpu.halted: cpu.step()
                    print(cpu.snapshot())
                elif parts[0] in ("c","continue"):
                    cpu.run(x.steps); print(cpu.snapshot()); print(cpu.output_text(),end="")
                elif parts[0] in ("m","mem") and len(parts)>1:
                    addr=int(parts[1].replace("$","0x"),0); count=int(parts[2],0) if len(parts)>2 else 16
                    print(" ".join("{:02X}".format(cpu.mem[(addr+i)&65535]) for i in range(count)))
                else: print("unknown command")
if __name__=="__main__": main()
