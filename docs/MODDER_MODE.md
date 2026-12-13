# Developer options

You can create and run mods with developer tools off. To inspect a site, edit the existing lines in `mod_configs/mod_loader.ini`, save and restart on a [recognized build](GAME_VERSIONS.md).

```ini
modder mode = true
inspector key = Ctrl+F6
hot reload = false
test mod =
```

- Open the [inspector](INSPECTOR.md) with Ctrl+F6 in a site.
- Set `hot reload = true` to reload [compatible native plugins](HOT_RELOAD.md). Restart for loader manifest and event changes. Use the game's Reload button for directly installed machines on the new staging2 build.
- Set `test mod = my_folder` for one package you are porting. It ignores only that folder's game pin, for as long as the setting remains. File, dependency, machine-format and runtime checks still apply. Use a disposable profile and clear the value afterward.

The F10 menu and extended Luau have independent settings. Turn modder mode off before verifying a player release.
