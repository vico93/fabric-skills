---
name: ornithe-client-rendering
description: Add or debug client HUDs, text, screens, tooltips or world drawing on Ornithe's historical Minecraft versions. Use to find the actual Feather render path and available OSL hooks, especially with old GUI coordinates or OpenGL state.
---

# Draw on an Ornithe client

For a user-chosen version, follow **Select a supported Minecraft target** in `ornithe-project-setup`. Identify the **client** jar and Feather build. Read the target's own HUD or screen drawing the element closest to yours. Record its owner, method descriptor, coordinate space, text renderer and render state. Early Classic builds may lack the HUD, screens, fonts or player state that later versions have. If the requested surface is absent, present alternatives grounded in that game's actual draw loop.

## Find the draw path

- **HUD:** Prefer an event if the installed module has one for the target. Otherwise identify the vanilla HUD render method and use a small client mixin (`ornithe-mixins`). Check where the projection is set and where earlier code may return; decide whether to draw below or above chat, menus and other overlays.
- **Screen/widget/tooltip:** Follow a vanilla screen or inventory slot from input through rendering. Match its GUI scale and mouse-coordinate conversion, text widths, clipping and z-order. Override the narrow screen method when you own the screen; avoid intercepting every tooltip just to change one item's text.
- **World drawing:** Identify the camera origin, partial-tick interpolation and matrix/depth/blend state used by a nearby vanilla pass. Transform world coordinates into camera-relative coordinates once. On fixed-function OpenGL versions, pair matrix pushes/pops and restore changed colour, texture, depth and blend state on every exit. Later versions may use different wrappers; use the API in the resolved client jar.

For comparison, in the early Classic client `c0.0.12a_03-200018`, [Gen 2 Feather build 2](https://meta.ornithemc.net/v3/versions/gen2/feather/c0.0.12a_03-200018) maps `com.mojang.minecraft.Minecraft#render(F)V` and `tick()V`. Start tracing that render method to find an appropriate 2D pass. Its existence alone doesn't establish that a return injection runs with a GUI projection. Even the package root differs from the release example below.

## Worked HUD path: Minecraft 1.7.2, Gen 2

With Feather build 2 the vanilla owner is `net.minecraft.client.gui.GameGui`, the draw method is `render(FZII)V`, and `client.textRenderer.drawWithShadow(text, x, y, color)` draws in GUI coordinates. Use a client-only, non-cancelling return injection. Check `client.player != null`, the mod toggle and `!client.options.hideGui`. There is no need to change the projection or allocate a buffer to draw a line of HUD text here.

Build a coordinate label on the client tick, then reuse it on each frame. Floor rather than truncate negative coordinates. On this client `player.shape.minY` is the feet height. Invalidate the cache when leaving the world or changing the displayed data; keep configuration and resource I/O out of the render path. Use the translation and font classes from the **target** (1.7.2 uses `.lang` resources and the client `I18n.translate`). The names and descriptor in this paragraph are an example, not a cross-version ABI.

## Verify visually

Open a world, toggle the overlay and F1, cross a negative coordinate, open a menu, resize the window/change GUI scale, and return to the title screen. For HUD modifications check overlap with debug/chat and the vanilla hotbar. For a new world pass also test transparency and the next vanilla pass: incorrect restoration often breaks *later* drawing. Compiling an injector doesn't establish that it renders on screen.

## Common mistakes

- Registering a modern Fabric HUD callback or importing `DrawContext` without finding it in the old game or libraries.
- Drawing in framebuffer pixels when vanilla expects scaled GUI coordinates, or hardcoding an alpha convention from another font renderer.
- Polling raw keys or saving settings every frame; log/config/input work belongs outside the draw callback.
- Referencing the renderer from a shared initializer, or treating a successful client launch as dedicated-server verification.
