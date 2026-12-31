"""One daily iOS build sequence per app, including Release and archives."""
import argparse
import fcntl
import os
from datetime import date
from pathlib import Path

# All channels and extensions of this app share the original Debug counter.
APP = "com.ddonlien.gittogether.ios"


def reserve(folder, today, latest=""):
    folder.mkdir(parents=True, exist_ok=True)
    with (folder / "lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        counter = folder / "counter"
        prefix = f"{today:%y.%m%d}."
        last = int(latest[len(prefix):]) if latest.startswith(prefix) else 0
        if counter.exists():
            day, previous = counter.read_text().split()
            if day == today.isoformat():
                last = max(last, int(previous))
        number = last + 1
        temp = folder / "counter.tmp"
        temp.write_text(f"{today.isoformat()} {number}\n")
        temp.replace(counter)
        return f"{prefix}{number}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["reserve"], nargs="?")
    parser.add_argument("--latest", default="", help="Latest TestFlight build in this version")
    args = parser.parse_args()
    state = Path.home() / "Library/Application Support/iOS Local Builds" / APP
    if args.command == "reserve":
        print(reserve(state, date.today(), args.latest))
        return

    env = os.environ
    if (env.get("ACTION") not in ("build", "install", "archive")
            or env.get("PLATFORM_NAME") not in ("iphoneos", "iphonesimulator")):
        return
    # CI and local distribution pass a previously reserved number to xcodebuild.
    if env.get("IOS_RESERVED_BUILD_NUMBER"):
        if env["IOS_RESERVED_BUILD_NUMBER"] != env.get("CURRENT_PROJECT_VERSION"):
            raise SystemExit("Reserved iOS build number differs from CURRENT_PROJECT_VERSION")
        return
    version = reserve(state, date.today())
    output = Path(env["SRCROOT"]) / ".local-build.xcconfig"
    staging = output.with_suffix(f".{os.getpid()}.tmp")
    staging.write_text(f"CURRENT_PROJECT_VERSION[sdk=iphone*] = {version}\n")
    staging.replace(output)
    print(f"iOS build {version}")


if __name__ == "__main__":
    main()
