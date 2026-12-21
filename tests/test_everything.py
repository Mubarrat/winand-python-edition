import unittest

from winand.art import DalvikBytecodeInterpreter
from winand.binder import BinderDriver
from winand.bionic import translate_syscall


class WinAndPythonTests(unittest.TestCase):
def test_binder_roundtrip(self):
driver = BinderDriver()

result = driver.transact(
1,
{"package": "com.example.calculator"},
)

self.assertEqual(result["status"], "OK_ISH")
self.assertEqual(
result["echo"]["payload"]["package"],
"com.example.calculator",
)

def test_art_add_int(self):
interpreter = DalvikBytecodeInterpreter()

self.assertEqual(
interpreter.execute_instruction("add-int", 2, 2),
4,
)

def test_art_rejects_unknown_opcode(self):
interpreter = DalvikBytecodeInterpreter()

with self.assertRaises(NotImplementedError):
interpreter.execute_instruction("invoke-super", 1, 2)

def test_syscall_translation(self):
self.assertEqual(
translate_syscall("SYS_futex"),
"WaitForSingleObjectEx_Maybe",
)


if __name__ == "__main__":
unittest.main()