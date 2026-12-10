import unittest
from asm8.assembler import assemble
from asm8.cpu import CPU,C
class CPUTests(unittest.TestCase):
    def execute(self,source):
        image,_,_=assemble(source); cpu=CPU(image); cpu.run(1000); return cpu
    def test_console(self):
        cpu=self.execute(".org $0200\nLDI A, 'X'\nOUT $F0, A\nHALT")
        self.assertEqual(cpu.output_text(),"X")
    def test_add_carry(self):
        cpu=self.execute(".org $0200\nLDI A, 250\nADDI 10\nHALT")
        self.assertEqual(cpu.A,4); self.assertTrue(cpu.flags&C)
    def test_call_return(self):
        cpu=self.execute(".org $0200\nCALL sub\nHALT\nsub: LDI A, 7\nRET")
        self.assertEqual(cpu.A,7); self.assertTrue(cpu.halted)
    def test_load_store(self):
        cpu=self.execute(".org $0200\nLDI A, 99\nSTA $0400\nLDA $0400\nHALT")
        self.assertEqual(cpu.A,99)
