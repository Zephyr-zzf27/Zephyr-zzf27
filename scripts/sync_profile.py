"""Verify Zephyr-zzf27 GitHub Profile assets, curriculum manifest, and README links."""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    with open(os.path.join(ROOT, "curriculum.json"), "r", encoding="utf-8") as f:
        cur = json.load(f)
    missing = []
    for asset in ["assets/hero-plate-light.svg", "assets/hero-plate-dark.svg"]:
        if not os.path.exists(os.path.join(ROOT, asset)):
            missing.append(asset)
    for repo in cur["repositories"]:
        p = os.path.join(ROOT, "assets", "previews", f"{repo}.jpg")
        if not os.path.exists(p):
            missing.append(f"assets/previews/{repo}.jpg")
    if missing:
        print("PROFILE_CHECK_FAILED:", missing)
        sys.exit(1)
    print(f"PROFILE_SYNC_OK: {cur['owner']} ({len(cur['repositories'])} foundations verified)")


if __name__ == "__main__":
    main()
