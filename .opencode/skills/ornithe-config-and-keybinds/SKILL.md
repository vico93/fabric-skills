---
name: ornithe-config-and-keybinds
description: Implement rebindable controls, toggle keys, persistent settings or a config screen in an Ornithe mod. Use when keys repeat or never fire, choosing OSL Keybinds/Config, or adapting input and language resources between historical Minecraft clients.
---

# Input and settings on historical clients

For a user-chosen version, follow **Select a supported Minecraft target** in `ornithe-project-setup`. Use that skill's lookup recipe with the exact client game ID and Calamus generation to find matching [OSL](https://github.com/OrnitheMC/ornithe-standard-libraries) `keybinds`, `entrypoints`, `lifecycle-events`, `config` and resource-loading variants as needed. Check **each used** module's manifest ID and dependencies. Determine the input backend from the target client libraries: an LWJGL 2 `Keyboard` code and an LWJGL 3 GLFW key are different values. Check classic clients for an actual controls screen/key abstraction before offering rebinding.

## Register once; consume presses on ticks

For **1.7.2, Fabric/Gen 2, OSL Keybinds 0.3.0**, subscribe in the OSL `client-init` entrypoint, before options are loaded. These names come from `net.ornithemc.osl.keybinds.api`. Keep the returned Feather `net.minecraft.client.options.KeyBinding` in a client field:

```java
KeybindEvents.REGISTER_KEYBINDS.register(() -> {
    toggleKey = KeybindRegistry.register("key.examplemod.toggle_hud",
            Keyboard.KEY_H, "key.category.examplemod.main");
});
MinecraftClientEvents.TICK_END.register(client -> {
    while (toggleKey != null && toggleKey.consumeClick()) {
        toggleHud();
    }
});
```

Here `Keyboard` is `org.lwjgl.input.Keyboard` and `MinecraftClientEvents` is in `net.ornithemc.osl.lifecycle.api.client`. Registering during the keybind event lets vanilla load the user's saved override. A held-key test is appropriate for continuous movement, not a toggle. On a version without `consumeClick()`, inspect the actual key/OSL extension for edge events, or track a press transition and reset it on focus loss. Let the user rebind the key. Keep chat and text input working.

At the other end of the range, the [Keybinds variant for 1.14.4](https://meta.ornithemc.net/v3/versions/gen2/osl/keybinds/1.14.4/0.3.0) also has a `register` overload taking `InputConstants.Type`. Use that client's GLFW key codes; importing `org.lwjgl.input.Keyboard` from the 1.7.2 example will not work.

Use the resource format/case of the matching vanilla assets. Compare `assets/examplemod/lang/en_US.lang` in 1.7.2 with `assets/examplemod/lang/en_us.json` in 1.14.4. Verify how the mod resource pack is discovered (`osl-resource-loader` where required). Very early clients may need a target-specific localization hook.

## Persist settings independently of input

- For a few local values, a Java `Properties` file needs no third-party library. If the target supplies a compatible Gson, JSON is another option. Resolve the config directory through the **selected** loader API (Fabric: `FabricLoader.getInstance().getConfigDir()`); do not put config next to the game jar or derive it from the process working directory.
- Load once after the loader is ready. Start with defaults, handle missing/older fields, clamp numeric settings, and keep the last usable settings on a bad reload. Report malformed input without silently destroying the user's file. Create the parent directory and write changes through a temporary sibling then rename it, with a replacement fallback for filesystems without atomic moves. Save when values change, not per frame.
- For nested options or serialization, inspect the installed OSL Config API and game variant before using its option/serializer types. Build a client config screen from the target's vanilla screens if needed. Integrate a third-party menu only when that exact loader/game/generation has a compatible build; keep optional screen classes out of hard-linked entrypoints.
- Keep client preferences separate from server rules. A key sends a request when multiplayer is supported; authoritative rules stay on the server (`ornithe-networking`).

Test holding the key, rebinding it in Controls, restarting, missing and malformed config, and returning from a world to a menu. On a mod that also runs on servers, verify no server entrypoint loads input, GUI or the LWJGL classes.

## Common mistakes

- Checking `Keyboard.isKeyDown(KEY_H)` every frame after registering a rebindable key.
- Registering keys after vanilla loads options or registering a second listener every time a world opens.
- Mixing GLFW and LWJGL 2 constants, or assuming every game supports key categories, localized labels, JSON assets or a GUI config library.
- Requiring a client-only OSL module on a server, or publishing server-authoritative options as mere local toggles.
