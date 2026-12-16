"""Run a disposable iOS simulator app only on an existing arm64 CI host.
Do not download runtimes or use, erase, shut down, or modify existing devices.
"""
import json
import pathlib
import platform
import plistlib
import re
import subprocess
import tempfile
import time

def run(*cmd,timeout=30):
    return subprocess.check_output(cmd,text=True,timeout=timeout).strip()

def wait_for_boot(udid):
    print("Waiting for disposable simulator boot (max 210 seconds)",flush=True)
    try:
        run("xcrun","simctl","bootstatus",udid,"-b",timeout=210)
    except subprocess.TimeoutExpired as exc:
        print("Simulator boot readiness timeout; app not yet launched",flush=True)
        print("Boot output:",str(exc.stdout or "")[-4000:],flush=True)
        state=None
        try:
            devices=json.loads(run("xcrun","simctl","list","devices","-j",timeout=10))
            for group in devices.get("devices",{}).values():
                for device in group:
                    if device.get("udid")==udid:
                        state=device.get("state")
                        print("Disposable simulator state:",state,flush=True)
        except (subprocess.SubprocessError,ValueError):
            pass
        # Data migration may stall even with a booted simulator. Only a real
        # successful app install, launch and ABI sentinel can pass the smoke.
        output=exc.stdout or b""
        if isinstance(output,bytes):output=output.decode("utf-8","replace")
        if state=="Booted" and "Waiting on Data Migration" in output:
            print("Boot migration incomplete; attempting actual app acceptance on disposable simulator",flush=True)
            return
        raise
    print("Simulator boot readiness passed",flush=True)

def select_runtime(catalog):
    # Prefer the oldest compatible installed runtime instead of repeatedly
    # selecting the newest migration-prone runtime. Never download an image.
    candidates=[]
    for runtime in catalog.get("runtimes",[]):
        if not runtime.get("isAvailable") or not runtime["identifier"].startswith("com.apple.CoreSimulator.SimRuntime.iOS-"):
            continue
        version=tuple(map(int,runtime["version"].split(".")))
        if version[0]<15:continue
        for device in catalog.get("devices",{}).get(runtime["identifier"],[]):
            if device.get("isAvailable") and device.get("deviceTypeIdentifier") and device.get("name","").startswith("iPhone"):
                candidates.append((version,runtime["identifier"],device["deviceTypeIdentifier"]))
    return min(candidates) if candidates else None

def main():
    if platform.system()!="Darwin" or platform.machine()!="arm64":
        print("BLOCKED: arm64 macOS simulator host required");return
    catalog=json.loads(run("xcrun","simctl","list","-j"))
    selection=select_runtime(catalog)
    if selection is None:
        print("BLOCKED: no installed compatible iPhone runtime/type");return
    version,runtime_id,kind=selection
    print("Selected installed iOS runtime:",runtime_id,"device type:",kind,flush=True)
    root=pathlib.Path.cwd()
    lib=root/"target/aarch64-apple-ios-sim/release/libwrapper_core.a"
    if not lib.is_file():raise RuntimeError("simulator library missing")
    bundle="it.cryopg.wrapper.cismoke"
    with tempfile.TemporaryDirectory() as d:
        app=pathlib.Path(d)/"CryPGSmoke.app";app.mkdir()
        (app/"Info.plist").write_bytes(plistlib.dumps({"CFBundleIdentifier":bundle,"CFBundleExecutable":"CryPGSmoke","CFBundleName":"CryPGSmoke","CFBundlePackageType":"APPL","CFBundleVersion":"1","CFBundleShortVersionString":"1.0","MinimumOSVersion":"15.0","UIDeviceFamily":[1],"UILaunchScreen":{}}))
        sdk=run("xcrun","--sdk","iphonesimulator","--show-sdk-path")
        run("xcrun","--sdk","iphonesimulator","clang","-target","arm64-apple-ios15.0-simulator","-isysroot",sdk,"-fobjc-arc","-I",str(root/"include"),str(root/"mobile/ios/SimulatorSmoke.m"),str(lib),"-framework","UIKit","-framework","Foundation","-framework","Security","-framework","SystemConfiguration","-o",str(app/"CryPGSmoke"),timeout=90)
        run("codesign","--force","--sign","-",str(app))
        udid=None
        try:
            candidate=run("xcrun","simctl","create","CryPG-CI-Disposable",kind,runtime_id)
            if not re.fullmatch(r"[A-Fa-f0-9-]{36}",candidate):raise RuntimeError("invalid new simulator identifier")
            udid=candidate
            run("xcrun","simctl","boot",udid,timeout=60)
            wait_for_boot(udid)
            run("xcrun","simctl","install",udid,str(app),timeout=45)
            print("Simulator app installed; launching native ABI smoke",flush=True)
            try:
                run("xcrun","simctl","launch",udid,bundle,timeout=60)
            except subprocess.TimeoutExpired as exc:
                print("FAIL: app launch timed out; no runtime acceptance",flush=True)
                print("Launch output:",str(exc.stdout or "")[-2000:],flush=True)
                raise
            container=pathlib.Path(run("xcrun","simctl","get_app_container",udid,bundle,"data"))
            result=container/"Documents/crypg-smoke.txt"
            for _ in range(30):
                if result.is_file():break
                time.sleep(1)
            if not result.is_file() or result.read_text()!="PASS":raise RuntimeError("iOS simulator ABI result missing or failed")
            print("iOS simulator app native ABI and overflow smoke passed")
        finally:
            if udid:
                # Only this invocation's newly created disposable simulator.
                subprocess.run(["xcrun","simctl","shutdown",udid],timeout=30,check=False)
                subprocess.run(["xcrun","simctl","delete",udid],timeout=30,check=True)
if __name__=="__main__":main()
