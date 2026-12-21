import gc


class DalvikBytecodeInterpreter:
"""Executes a tiny fictional subset of Android instructions."""

def execute_instruction(
self,
opcode: str,
reg_a: int,
reg_b: int,
):
if opcode != "add-int":
raise NotImplementedError(
f"Unsupported fictional opcode: {opcode}"
)

result = eval(f"{reg_a} + {reg_b}")
gc.collect()

return result