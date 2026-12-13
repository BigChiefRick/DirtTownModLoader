# Making Dirt Town mods

Start with what the player should install.

1. **A machine the game can load.** Use the [official format](OFFICIAL_MODS.md). Deliver a folder the player can put in the game's MODS location. The optional [checker](../tools/README.md) runs without the DLL.
2. **A change to game files or a site.** Try the [ten-line edit](QUICKSTART.md), then see [packaging examples](MAKING_MODS.md) and the [manifest reference](MOD_FORMAT.md).
3. **Custom behavior.** Use the game's machine scripts first. If you need more, check [extended Luau](LUAU.md) or the [native SDK](CODE_MODS.md). List the extra requirement in your release notes.

## Reference

- [Game files](GAME_FILES.md), [models](MODELS.md) and [offline tools](../tools/README.md)
- [Build IDs](GAME_VERSIONS.md), [migration from 3.x](COMPATIBILITY.md) and [troubleshooting](TROUBLESHOOTING.md)
- [Developer options](MODDER_MODE.md), [inspector](INSPECTOR.md) and [hot reload](HOT_RELOAD.md)
- [Loader internals](HOW_IT_WORKS.md) and [release checklist](ROADMAP.md)
