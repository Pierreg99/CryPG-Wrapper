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

def main():
    if platform.system()!="Darwin" or platform.machine()!="arm64":
        print("BLOCKED: arm64 macOS simulator host required");return
    catalog=json.loads(run("xcrun","simctl","list","-j"))
    runtimes=[r for r in catalog.get("runtimes",[]) if r.get("isAvailable") and r["identifier"].startswith("com.apple.CoreSimulator.SimRuntime.iOS-")]
    types=[d for d in catalog.get("devicetypes",[]) if d.get("name","").startswith("iPhone")]
    if not runtimes or not types:
        print("BLOCKED: installed iOS runtime or device type unavailable");return
    runtime=max(runtimes,key=lambda r:tuple(map(int,r["version"].split("."))))
    # Select an available device type already represented under this runtime.
    existing=catalog.get("devices",{}).get(runtime["identifier"],[])
    candidates=[d for d in existing if d.get("isAvailable") and d.get("deviceTypeIdentifier") and d.get("name","").startswith("iPhone")]
    if not candidates:
        print("BLOCKED: no installed compatible iPhone device type");return
    kind=candidates[0]["deviceTypeIdentifier"]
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
            candidate=run("xcrun","simctl","create","CryPG-CI-Disposable",kind,runtime["identifier"])
            if not re.fullmatch(r"[A-Fa-f0-9-]{36}",candidate):raise RuntimeError("invalid new simulator identifier")
            udid=candidate
            run("xcrun","simctl","boot",udid,timeout=60)
            wait_for_boot(udid)
            run("xcrun","simctl","install",udid,str(app),timeout=45)
            run("xcrun","simctl","launch",udid,bundle,timeout=30)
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
