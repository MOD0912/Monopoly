# Multiplayer (REST + SSE)

This repo now includes a minimal multiplayer scaffold that avoids writing raw socket code:

- Server: FastAPI with REST endpoints for actions + an SSE stream for events.
- Client: Ursina app sends actions via REST and listens to SSE in a background thread.

## Install

```bash
pip install -r requirements.txt
```

## Run server

```bash
python run_server.py --host 0.0.0.0 --port 8000
```

## Run multiplayer client

Host a new game:

```bash
python multiplayer_main.py --server http://127.0.0.1:8000 --host --name Alice
```

Join an existing game:

```bash
python multiplayer_main.py --server http://<server-ip>:8000 --game <game_id> --name Bob
```

Controls (MVP):
- `space`: roll dice (only on your turn)
- `e`: end turn

Notes:
- This is an MVP scaffold: server is authoritative for dice + movement events, but it does not yet implement full Monopoly rules (rent, trades, cards, jail, etc.).
- For internet play, add authentication (don’t trust `player_id` as a credential).
# Monopoly (Ursina)

3D Monopoly board prototype built with the **Ursina** game engine.

## Run

From the repo root:

```bash
python main.py
```

Notes:
- Run from the repo root so Ursina can find `assets/`.
- The current game starts in fullscreen.

## Requirements

This project is a Python app using Ursina (Panda3D).

Install dependencies with:

```bash
python -m pip install -r requirements.txt
```

## Assets

- Board texture(s): `assets/Board1.jpg`, `assets/Printables.jpg`, etc.
- Dice model: `assets/pieces/models/dice.glb`
- Piece textures/gifs: `assets/pieces/textuers/`

## Controls

- `Space`: Roll dice
- `M`: Move by 1 (debug)
- `1`: Standard camera view (animated)
- `2`: Top-down camera view (animated)
- `3`: Rotate board
- `4`: Toggle board texture (Mario / Classic)
- `Escape`: Quit (with a surprise)

## Project Structure

The project has been refactored into a modular structure:

- `main.py`: Entry point. Initializes the app and entities.
- `game.py`: Core game logic (`Main` class).
- `board.py`: Board generation and rendering.
- `player.py`: Player pieces.
- `camera.py`: Camera controls (uses smooth animations).
- `dice.py`: Dice physics.
- `ui.py`: UI management.
- `card.py`: Card data structure.
