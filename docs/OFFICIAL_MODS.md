# Machines through Dirt Town's MODS page

## Start with the game

Use the guide and examples for the game build you're targeting. Pack your model with the game's tools and put your mod's files together in a folder named for your mod. Its own `mod.toml` contains the game format. Ordinary engine, wheel, cab and machine-script features work without the loader.

1. With Python 3.11 or newer, run `python tools/dt_check.py path/to/my_truck` from the SDK directory for a format 2 package. Treat this as a first pass. It cannot verify behavior or every game rule.
2. Place `my_truck/` directly inside the folder shown on the game's MODS page. Check for `mods/my_truck/mod.toml` in that profile.
3. On staging2 `3c3449b46d64`, press **Reload** on the MODS page. On older builds restart the game. Check the list and try the station. Look for `mod:` lines in the profile's `log/run.*.log` if the game refuses it.
4. Ship that folder. Only list the loader as required if your mod actually relies on one of its features.

## Native dependencies

On staging2 `3c3449b46d64` the game understands dependency rows in a format 2 machine manifest. Reference the other native mod's ID. For example, an attachment pack that needs version 2 of a carrier pack can declare

```toml
[[requires]]
id = "carrier_pack"
min_version = 2
```

Use a separate row per dependency. Avoid duplicates and self-references. The offline checker validates row shape. The game checks that the required mod and version are actually available.

## Workshop and multiplayer

Use the game to subscribe, publish, turn native mods on or off and join a host with different machines. Host-provided content can be temporary. Leave Workshop and session folders to the game. A host's native mod list does not install loader plugins. Leave extended Luau off unless you trust every active script, including any supplied by the host.

For a machine you publish, keep the working copy in a manual game folder. Exclude `workshop.toml` and `.workshop.toml` from loader ZIPs. The loader leaves a published folder in place when it sees either file. Reload refreshes native content. Restart after changing loader packages, wrappers or settings.

## Optional ZIP for players who use the loader

For a collection distributed through the loader, put the same files inside a thin wrapper.

```text
mods/my_truck/mod.toml                     # name = "My truck"
mods/my_truck/official/my_truck/mod.toml   # game manifest
mods/my_truck/official/my_truck/...        # flat game package
```

The loader selects matching payloads by format, stages them, verifies file hashes and installs them for detected local profiles. The game still validates and runs them. An outer `enabled = false` disables this wrapper. Put an optional plugin in its own package.

If the same destination already holds a manual install, that copy wins. A `.modloader` marker identifies managed copies. Edit the source package because edits in a managed copy may be replaced. A previous version and retired copies can remain in `.dt-loader` beside the profile's mods directory. Back these up before removing them. On the first run with no profile, restart after the game creates one.

## Format 2 on staging2

Build `3c3449b46d64` adds a carrier's `[bracket]`, an attachment's `[hooks]`, an optional `[bucket]` and hydraulic audio in `[[ram_voice]]`. A bracket needs a driver's seat. A hooked attachment has one body. Use a ram voice or a bed voice on a machine, with only one of those two systems active. These are game features. The old loader catalog and bucket rows remain retired.

Build `4b79ec0bbdee` includes road drive, winches, decks, passenger seats, recovery rings, key fobs and driver rim support. Earlier builds can use the same format number with fewer features. Prefer the matching game guide for field names and limits. [Build IDs](GAME_VERSIONS.md)

## dt_glb.py

`tools/dt_glb.py` turns a `.mesh` (ours or the game's) into a GLB shaped for the game's packer.

```
python dt_glb.py truck.mesh truck.glb --wheel wheel_fl --drop "wheel_??" --drop "chain_*"
python dt_glb.py dump.mesh dump.glb --merge hoist_lo=ram_stage0,ram_stage1,ram_stage2 --node hoist_base=frame@0,1.45,11.05
```

| option | does |
|---|---|
| `--drop PATTERN` | leaves out parts (and their children) whose name matches |
| `--merge NEW=A,B,C` | joins parts into one |
| `--parent CHILD=PARENT` | hangs a part from another, where it stands |
| `--rename OLD=NEW` | renames a part (a `[[body]]` mesh, a link) |
| `--wheel PART[=NAME]` | makes PART the wheel node: at the root, unturned, nothing under it |
| `--node NAME=PARENT@X,Y,Z` | an empty node, a pin for a link or cylinder |
| `--keep-empty` | keeps parts with no triangles |

In Python, `dt_glb.Model` does the same and more (`reframe` a part around a pin, `world`, `children`), which is how
our own build scripts make every official item from the loader models.
