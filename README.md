# py2d-game-core

## What This Repository Is

This repository is an extracted subset of a game project:
a backend-agnostic 2D game engine layer with a pygame backend.
It demonstrates architectural and engineering decisions, not a finished engine.

This repository is published incrementally. Some components may be published later.

---

## What This Repository Is NOT

* ❌ A full-featured game engine
* ❌ A finished framework
* ❌ A replacement for existing engines

This project started as a pygame-based game, not as a theoretical framework.
The actual game built on top of this codebase is not yet public.

---

## Architecture

```mermaid
flowchart TD
    Game[Game Code]
    Interfaces["Engine Interfaces (backend-agnostic)"]
    Backend["Pygame Backend Implementation"]

    Game --> Interfaces
    Interfaces --> Backend
```

Backend-independent interfaces ensure no backend-specific logic leaks into game code.

---

## Frame Lifecycle

```python
while system.is_running:
    system.begin_frame()   # input + system events

    update_game_logic(timing.delta())
    render_game(renderer)

    system.end_frame()     # present + timing

system.quit()
```

The game code:

* depends only on clean interfaces and never calls pygame directly
* has full, explicit control over the frame lifecycle  
  (`begin_frame` → game logic → `end_frame`)
* never manages timing or display presentation

---

## Current State

Planned public additions include:

* minimal runnable examples
* input abstraction layer
* higher-level game-facing layer above the engine

---

## License

MIT
