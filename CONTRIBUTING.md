# Contributing to NX-spaces Content

Thank you for making a game for NX-spaces. This repository accepts game packs through pull requests.

## Rules

- Make your own content, or use content you have permission to share.
- No hateful, illegal, stolen, or misleading content.
- Use one pull request for one game. Add a new folder and a new pack; do not change other authors' games in the same pull request.
- The game ID must use lowercase letters, digits, `_` or `-`, for example `crystal_cave`.
- `pack.ini` values must use printable ASCII only. The client font shows ASCII text.
- Keep packs small. The client accepts downloads up to 32 MB, but most games should be under 1 MB.
- Update `index.json` with `python3 scripts/update_index.py`. Do not edit it by hand.
- The game must be playable offline and single-player.

Maps are not supported by the NX-spaces client yet. The `maps/` folder is reserved for map packs. Map submissions will open when the Maps tab ships.

## Steps

1. Read the full guide: [Create and submit a game](https://github.com/Bizzerowasnotavailable/NX-spaces/blob/main/docs/CREATE_A_GAME.md).
2. Clone your fork of this repository and create a branch:

   ```sh
   git clone https://github.com/<your-name>/NX-spaces-content.git
   cd NX-spaces-content
   git checkout -b add-my-game
   ```

3. Put your game source files in `games/<id>/`:

   ```text
   games/my_game/activity.png
   games/my_game/map.nxmap
   games/my_game/main.lua
   games/my_game/pack.ini
   ```

4. Build the pack with the NX-spaces pack tool. The tool has no dependencies and builds on Windows, Linux, and macOS:

   ```sh
   git clone https://github.com/Bizzerowasnotavailable/NX-spaces.git
   cargo build --release --manifest-path NX-spaces/tools/nxspaces/Cargo.toml
   # Windows: use nxspaces.exe; Linux/macOS: ./nxspaces
   nxspaces validate games/my_game
   nxspaces pack games/my_game packs/my_game.nxgame
   ```

5. Update `index.json` and run the local checks:

   ```sh
   python3 scripts/update_index.py
   python3 scripts/check_packs.py
   python3 scripts/update_index.py --check
   ```

6. Commit, push to your fork, and open a pull request. Fill in the pull request template.

   ```sh
   git add games/my_game packs/my_game.nxgame index.json
   git commit -m "Add my_game"
   git push origin add-my-game
   ```

## What the pull request check does

Every pull request runs GitHub Actions:

- `nxspaces validate games/<id>` for each game folder. This checks `activity.png`, `map.nxmap`, `main.lua`, and `pack.ini`.
- `python3 scripts/check_packs.py`: checks that `packs/<id>.nxgame` exists and contains exactly the same files as `games/<id>/`. If you change a source file, rebuild the pack.
- `python3 scripts/update_index.py --check`: checks that `index.json` matches the packs.

Fix all errors before you ask for a review. A maintainer will review the game and merge the pull request. After the merge, the game appears in the client's online list.
