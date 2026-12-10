import unittest
from asm8.assembler import assemble,AssemblyError
class AssemblerTests(unittest.TestCase):
    def test_encoding(self):
        image,sym,_=assemble(".org $0200\nentry: LDI A, 42\nHALT\n")
        self.assertEqual(sym["entry"],0x200)
        self.assertEqual(image[0x200:0x204],bytes([0x10,0,42,1]))
    def test_forward_label(self):
        image,_,_=assemble(".org $0200\nJMP done\n.byte 0\ndone: HALT\n")
        self.assertEqual(image[0x200:0x204],bytes([0x30,4,2,0]))
    def test_duplicate_label(self):
        with self.assertRaises(AssemblyError): assemble("x: NOP\nx: HALT")
