# Game builds

Use the build ID visible in the menu or the first lines of `mods/modloader.log`. Several builds share a version number. Steam branch names can change.

| Recognized build IDs | Machine format |
| --- | --- |
| `25c710534b58`, `3c3449b46d64`, `4b79ec0bbdee`, `5c25db8fe242`, `48a77946f76f` | 2 |
| `6567e33bb70c`, `d688fe6ae923` | 1 |

4.0.1 adds Dirt Town 0.2.0 public `25c710534b58` (Steam 27366926). It retains `3c3449b46d64` (Steam 27345207), which shipped on staging2 and then public. All seven Windows executables passed isolated startup checks. These checks do not exercise gameplay or multiplayer. Machine fields can differ even within a format.

Each plugin must support the running executable. On `25c710534b58` use Cab Screen 2.4.1, Diesel Smoke 2.1.6 and Dirt Town Trainer 1.5.7 or later. Older ones turn themselves off there. Mods pinned to `3c3449b46d64` are skipped on the newer build.

A loader mod may pin one build with `game = "3c3449b46d64"` or list several with `game = ["4b79ec0bbdee", "5c25db8fe242"]`. Matching accepts prefixes of at least seven digits. Use full IDs for clarity. Leave the key out for a portable package.

On a mismatch the package is skipped. Unknown builds skip native plugins and optional gameplay features. The loader still attempts compatible data mods and sites. Overrides require a recognizable file reader. [Developer testing](MODDER_MODE.md) allows a single named exception to a manifest pin.
