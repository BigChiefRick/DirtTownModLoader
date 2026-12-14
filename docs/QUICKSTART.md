# Your first file edit

On builds `25c710534b58` and `3c3449b46d64`, try changing the stock dirt bike's mass in a private test site. Install the loader and create `mods/lighter_bike/mod.toml` next to the game executable.

```toml
name = "Lighter bike"
version = "1.0"
loader = "4.0"
game = ["25c710534b58", "3c3449b46d64"]

[[site_edit]]
file = "machines/dirtbike.toml"
find = "mass = 190"
replace = "mass = 180"
```

Restart. Look for `machines/dirtbike.toml edited` in `mods/modloader.log`. Open the generated copy in `mods/.cache/machines/` and check its mass. Your source is the manifest. The cache is rebuilt and `data.pack` stays intact.

If the log says the text occurs zero times or more than once, check your build and other mods. Use more surrounding text to make a unique match. Rename the folder to `_lighter_bike` and restart to disable it. Old files in the cache can remain, so use the current log to confirm.

Prefer a visual example? Copy [data_mod](../examples/data_mod) to `mods/` to replace a store image. Neither example requires F10 or developer mode.
