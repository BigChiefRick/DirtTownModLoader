"""Optional staging2 test for the local release ZIPs. Uses a private temporary profile."""
import argparse
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

loader = Path(__file__).resolve().parents[1]
game = loader.parents[1]
releases = loader.parent / "releases"


def check(root, mode, extended):
    (root/"mod_configs/mod_loader.ini").write_text(
        "extended luau = true\nspawner = true\n" if extended else "")
    process = subprocess.run([root/"dirttown.exe", "--version"], cwd=root, capture_output=True,
                             timeout=35, env={**os.environ, "APPDATA": str(root/"profile"),
                                              "LOCALAPPDATA": str(root/"local")})
    log = (root/"mods/modloader.log").read_text(encoding="utf-8", errors="replace")
    print(mode, process.returncode)
    for line in log.splitlines():
        if line.startswith(("Plan:", "kit: game", "kit: the spawner", "cab_screen: 2.", "diesel_smoke: 2.",
                            "aggregate_yard_test:", "skip ", "Unsupported", "code mod FAILED")):
            print(line)
    required = ["kit: game 3c3449b46d64", "cab_screen: 2.4 on", "diesel_smoke: 2.1.5 on",
                "tick draw_item frame", "cab_screen camera"]
    if extended:
        required += ["Door operators ready via ML_TICK", "Career dispatch ready (1, 1)",
                     "luau: world.info: 10 of 10", "catalog yes with 34 stock rows",
                     "send back yes, owned list yes", "spawner: on"]
    else:
        required += ["spawner off, extended Luau off", "Enable extended luau"]
        assert "spawner: on" not in log and "API found and checked" not in log
    missing = [key for key in required if key not in log]
    errors = [s for s in ("CRASH:", "startup stopped", "code mod FAILED", "not what was expected",
                          "not hooked", "not one this mod knows", "no smoke", "could not be installed") if s in log]
    assert process.returncode == 0 and not missing and not errors, (missing, errors, log[-1400:])
    profile = root/"profile/Dirt Town/123"
    assert (profile/"sites/aggregate_yard_test/aggregate_yard_test.toml").is_file()
    assert (profile/"mods/ay_structures/ay_shop.toml").is_file()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--exe", type=Path, default=game/"dirttown.exe",
                        help="Path to the staging2 3c3449b46d64 executable")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory(dir=loader/"build/v4", prefix="staging-") as tmp:
        root = Path(tmp)
        shutil.copyfile(args.exe, root/"dirttown.exe")
        for file in ["steam_api64.dll", "data.pack"]:
            shutil.copyfile(game/file, root/file)
        shutil.copyfile(loader/"build/v4/version.dll", root/"version.dll")
        for name in ("mods", "mod_configs", "profile/Dirt Town/123/sites", "profile/Dirt Town/123/mods"):
            (root/name).mkdir(parents=True)
        for name in ["CabScreen_2.4.zip", "DieselSmoke_2.1.5.zip", "AggregateYard_1.0.1-staging2.zip"]:
            shutil.copyfile(releases/name, root/"mods"/name)
        check(root, "plugins only", False)
        check(root, "plugins, spawner and extended Luau", True)
