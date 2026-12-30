"""Reserve one build number per local iOS Debug build, shared by app and extensions."""
import fcntl
import os
from datetime import date
from pathlib import Path


def reserve(folder, today):
    folder.mkdir(parents=True, exist_ok=True)
    with (folder / "lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        counter = folder / "counter"
        number = 1
        if counter.exists():
            day, last = counter.read_text().split()
            if day == today.isoformat():
                number = int(last) + 1
        temp = folder / "counter.tmp"
        temp.write_text(f"{today.isoformat()} {number}\n")
        temp.replace(counter)
        return f"{today:%y.%m%d}.{number}"


if __name__ == "__main__":
    env = os.environ
    if (env["ACTION"] == "build" and env["CONFIGURATION"] == "Debug"
            and env.get("CI", "").lower() not in ("true", "1", "yes")
            and env["PLATFORM_NAME"] in ("iphoneos", "iphonesimulator")):
        state = Path.home() / "Library/Application Support/iOS Local Builds" / env["PRODUCT_BUNDLE_IDENTIFIER"]
        version = reserve(state, date.today())
        output = Path(env["SRCROOT"]) / ".local-build.xcconfig"
        staging = output.with_suffix(f".{os.getpid()}.tmp")
        staging.write_text(f"CURRENT_PROJECT_VERSION[config=Debug][sdk=iphone*] = {version}\n")
        staging.replace(output)
        print(f"Local iOS build {version}")
