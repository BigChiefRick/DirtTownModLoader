# Game builds

Use the build ID visible in the menu or the first lines of `mods/modloader.log`. Several builds share a version number. Steam branch names can change.

| Recognized build IDs | Machine format |
| --- | --- |
| `3c3449b46d64`, `4b79ec0bbdee`, `5c25db8fe242`, `48a77946f76f` | 2 |
| `6567e33bb70c`, `d688fe6ae923` | 1 |

4.0.0 was made for and run on Dirt Town 0.2.0 staging2 `3c3449b46d64` (Steam 27345207). The other builds only got a start-up check. Recognition alone does not guarantee every event or feature is available. Machine fields can differ even within a format. Check against the game's guide for the target build.

A loader mod may pin one build with `game = "3c3449b46d64"` or list several with `game = ["4b79ec0bbdee", "5c25db8fe242"]`. Matching accepts prefixes of at least seven digits. Use full IDs for clarity. Leave the key out for a portable package.

On a mismatch the package is skipped. Unknown builds skip native plugins and optional gameplay features. The loader still attempts compatible data mods and sites. Overrides require a recognizable file reader. [Developer testing](MODDER_MODE.md) allows a single named exception to a manifest pin.
