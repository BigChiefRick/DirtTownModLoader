# Package a loader mod

Pick a unique folder ID, such as `my_quarry`. Keep it stable across updates. A player's settings and other mods' dependencies use this name.

## Site with custom props

```text
mods/my_quarry/
  mod.toml
  sites/my_quarry/my_quarry.toml
  override/props/my_quarry/sign.mesh
```

Start from a site exported by the game. Keep its companion files beside the site's TOML. Use your own assets and refer to them by their path under `override/`. Use one `[[site_edit]]` with `append` for the extra rows you need in `props.toml`. Copy the structure of a matching entry for your build. A wholesale replacement of that file can discard other authors' props.

The loader copies top-level site files into each existing local profile's sites directory. Use a unique site name. It tracks its copies by size and timestamp, keeps manual files and skips changed copies. Back up work before testing an update. A missing source folder triggers cleanup of unchanged tracked files.

## Other starting points

- [Image swap](../examples/data_mod/README.md) for a whole-file replacement.
- [Stock machine edit](QUICKSTART.md) for a small change.
- [Hello plugin](../examples/code_mod/README.md) for an event and a configurable key.
- [Game-native machines](OFFICIAL_MODS.md) for new vehicles.

## Before sharing

Zip the `mods/<id>/` tree. Test the ZIP alone on a clean profile. Include the tested build ID, dependencies, required options and disable instructions. Keep backups, settings, cache files, private paths and the loader DLL out of the archive. Check the [manifest reference](MOD_FORMAT.md) if a file is missing.
