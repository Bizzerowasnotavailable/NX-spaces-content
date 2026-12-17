# NX-spaces Content

Community games and maps for [NX-spaces](https://github.com/Bizzerowasnotavailable/NX-spaces), a single-player content hub for Nintendo Switch homebrew.

The NX-spaces client reads [`index.json`](index.json) from this repository. Press **X** in the hub to check for new games, then press **A** on an online game to download it to the SD card.

## Play the games

- **In the client:** open the hub and press **X**. New games appear in the list with an Online tag. Press **A** to download.
- **By hand:** download a file from [`packs/`](packs/) and copy it to `sdmc:/switch/NX-spaces/games/` on your Switch, or to `%APPDATA%/eden/sdmc/switch/NX-spaces/games/` in the Eden emulator.

Get the client from [NX-spaces releases / dist](https://github.com/Bizzerowasnotavailable/NX-spaces).

## Games

| Game | Author | Version |
| --- | --- | --- |
| Base Sandbox | NX-spaces team | 0.1.0 |
| Sky Steps | NX-spaces community | 0.1.0 |

The full list is in [`index.json`](index.json).

## Submit a game

Anyone can submit a game with a pull request. The full guide is in [docs/CREATE_A_GAME.md](https://github.com/Bizzerowasnotavailable/NX-spaces/blob/main/docs/CREATE_A_GAME.md).

Short version:

1. Make a game folder with `activity.png`, `map.nxmap`, `main.lua`, and optional `pack.ini`. See the [format reference](https://github.com/Bizzerowasnotavailable/NX-spaces/blob/main/docs/FORMAT.md).
2. Validate and pack it with the `nxspaces` tool:
   ```sh
   nxspaces validate games/my_game
   nxspaces pack games/my_game packs/my_game.nxgame
   ```
3. Add your folder to `games/<id>/` and your pack to `packs/<id>.nxgame`.
4. Run `python3 scripts/update_index.py` and `python3 scripts/check_packs.py`.
5. Open a pull request. The validation workflow runs on every pull request and must pass.

Read [`CONTRIBUTING.md`](CONTRIBUTING.md) for the rules and the exact steps.

## Repository layout

```
games/<id>/          Game source (activity.png, map.nxmap, main.lua, optional pack.ini)
packs/<id>.nxgame    Built pack file that the client downloads
maps/                Reserved for map packs (client Maps tab is not ready yet)
index.json           Catalog read by the NX-spaces client
scripts/             Validation and index helpers
```

## Report a problem

Open an issue for a broken pack, a bad download, or a game that should be removed. For client bugs, use the [NX-spaces issue tracker](https://github.com/Bizzerowasnotavailable/NX-spaces/issues).

## Ownership

Each pack belongs to its author. By opening a pull request, you confirm that the content is your own work, or that you have permission to share it, and that it can be redistributed for free with NX-spaces. Do not submit stolen, hateful, or illegal content.
