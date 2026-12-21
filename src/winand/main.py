import argparse
import asyncio

from .android import AndroidEnvironment
from .art import DalvikBytecodeInterpreter
from .binder import BinderDriver
from .zygote import ZygoteProcess


async def boot_zygote_async(apk_path: str):
zygote = ZygoteProcess()
pid = zygote.spawn("com.android.calculator2")

print(
f"[Zygote] Spawned PID {pid} "
"(ETA: 3 business days)..."
)

await asyncio.sleep(0.1)

env = AndroidEnvironment()

print(f"[Bionic] Mapped SYS_futex -> {env.futex_impl}")

await asyncio.sleep(0.1)

binder = BinderDriver()
art = DalvikBytecodeInterpreter()

result = binder.transact(
1,
{
"apk": apk_path,
"intent": "android.intent.action.MAIN",
},
)

math_check = art.execute_instruction("add-int", 2, 2)

print(f"[ART] Verified 2 + 2 = {math_check}")
print(
f"[SurfaceFlinger] {env.flinger.composite_frame(1)} "
f"| Binder={result['status']}"
)

print("[WinAnd-Py] Simulation complete. No APK was executed.")


def cli_entrypoint():
parser = argparse.ArgumentParser(
description="WinAnd Python Edition",
)

parser.add_argument(
"--apk",
default="calculator.apk",
help="Fictional APK path for the simulation",
)

args = parser.parse_args()

asyncio.run(boot_zygote_async(args.apk))


if __name__ == "__main__":
cli_entrypoint()