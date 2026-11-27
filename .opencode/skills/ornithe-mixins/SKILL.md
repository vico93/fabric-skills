---
name: ornithe-mixins
description: Write, review or repair SpongePowered Mixins in Ornithe mods. Use for Feather targets and descriptors, side-specific mappings, injection points, accessors, MixinExtras, remapping or a mixin that fails to apply on an old Minecraft client or server.
---

# Mixins against Feather-mapped Minecraft

1. Identify the exact game, physical side, Calamus generation and Feather build. If choosing a new game target, follow **Select a supported Minecraft target** in `ornithe-project-setup`. On split projects verify the target in the appropriate subproject. Two jars can both call their namespace `intermediary` while using incompatible IDs.
2. Find the smallest existing hook first. Check the resolved OSL module and its game variant (for example, keybind registration or a lifecycle callback), vanilla extension points, or an accessor for private data. Inspect an OXL hook only if it actually ships for the target. Do not add a dependency solely because another Minecraft version has that event.
3. In the IDE or the wrapper's source-generation task, open the target under **this build's** Feather names. Check the declaring class, actual method body, argument and return types, staticness, and side. For an invocation inside it, verify the callee **and** how many matching instructions exist. Confirm descriptors in the named jar with `javap -p -s -classpath <named-jar> <class>` when a decompiler hides overloads, bridges or constructors. [Feather Diff](https://ornithemc.net/featherDiff) helps find renamed members, but does not show that an injection point still executes.

## Choose an injection

| Need | First choice |
|---|---|
| Observe a method before/after vanilla | Non-cancelling `@Inject` at `HEAD` or `RETURN`; `RETURN` matches normal returns, not thrown exceptions. |
| Change one expression/return value or wrap a call | If the selected loader/classpath includes a compatible MixinExtras version, use `@ModifyExpressionValue`, `@ModifyReturnValue` or `@WrapOperation`. Preserve the incoming value or call `original` as appropriate. |
| Read a private field or call a private method | Typed `@Accessor` / `@Invoker`; register the mixin interface and use it only after transformation. Check for access-widener support when broadening visibility instead. |
| Replace or skip vanilla logic | Narrow the hook to the actual operation. Explain why cancellation or `@Redirect` is necessary and what else gets bypassed. Treat an overwrite as a last resort. |

For **Fabric / Gen 2, Minecraft 1.7.2, Feather build 2**, the HUD target is `net.minecraft.client.gui.GameGui#render(FZII)V`. A minimal observer inside `@Mixin(GameGui.class)` is:

```java
@Inject(method = "render(FZII)V", at = @At("RETURN"))
private void examplemod$afterHud(CallbackInfo ci) {
    CoordinatesHud.draw(Minecraft.getInstance());
}
```

The handler needs no target arguments for this hook. If capturing them, follow the target descriptor in order, then the callback; use `CallbackInfoReturnable<T>` for a non-void target. Use `cancellable = true` only when you intend to replace a result or skip execution. Give injected members a mod-ID prefix; mark new fields/helpers `@Unique` where appropriate. Avoid numbering locals or instructions unless the evidence and fallback are explicit.

## Register and test

- Register the config in the selected loader's metadata, with a matching Java package and client/server list. Use `JAVA_8` for Java 8 code, and `defaultRequire: 1` for required injectors. A class referenced by common static initialization can still crash a server even if the mixin itself is client-only.
- Keep Minecraft targets in the project's named namespace during development; let Loom remap the artifact. Check the **published jar** (including refmap if the selected toolchain uses one). `remap = false` is only appropriate for a genuinely unmapped target, not a remedy for a wrong name.
- Launch on the real side and exercise the path. For injection failures enable `-Dmixin.debug.export=true` in the dev run JVM and inspect `.mixin.out` under its working directory. Compare the actual transformed instructions when two mods touch the same method. Record untested sides explicitly.

## Common mistakes

- Copying a Yarn/Mojang method name, or verifying the named target against a different Feather build or the other Gen 1 side.
- Treating `@At("TAIL")` as all exits, relying on an `ordinal` after bytecode changed, or overwriting a method just to draw once.
- Assuming MixinExtras is present in every old loader setup. Check the loader version **and** the resolved library before recommending an injector.
- Silencing a required injection with `require = 0`; a mod that launches but silently stops doing its job is still broken.
