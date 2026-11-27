---
name: ornithe-networking
description: Design or debug packets, custom channels, client requests, server validation and state sync in Ornithe mods. Use when choosing a historical protocol or OSL Networking variant, handling split client/server jars, or diagnosing desyncs and disconnects.
---

# Networking for an exact game and protocol

## Check that there are two peers

Identify the intended client **and** server IDs, loaders, mapping generations and actual game protocol. When asking the user to choose target IDs, validate each with **Select a supported Minecraft target** in `ornithe-project-setup`. An old single-player client may have no network transport; an early dedicated server may have a different version ID; a merged mapping file is not evidence of an integrated server. For a local-only feature on a game without the required protocol, implement it locally. For multiplayer, verify a real compatible pair before designing a packet.

Check `ornithe-project-setup` for OSL lookup. In the [networking module source](https://github.com/OrnitheMC/ornithe-standard-libraries/tree/gen2/libraries/networking), select the library release and game range corresponding to the **resolved jar** on each side. Verify any required transport implementation (`networking-impl` where applicable), its runtime dependency and how it handles peers without the mod. The vanilla packet table, channel encoding/length, buffer type and threading can change across versions. Do not assign a spare vanilla packet ID or assume modern Fabric payload registries.

## Example: a small client request

These API names are for **Minecraft 1.7.2, Gen 2, OSL Networking 0.10.0**. Imports for channels are under `net.ornithemc.osl.networking.api`; the identifier type is `net.ornithemc.osl.core.api.util.NamespacedIdentifier`. The OSL classes with `ClientPlayNetworking` / `ServerPlayNetworking` names are not Fabric API classes.

Register a channel on **both** peers before registering listeners. For a client-to-server request allow only the serverbound direction:

```java
NamespacedIdentifier ping = ChannelRegistry.register(
        ChannelIdentifiers.from("examplemod", "ping"), false, true);
```

In a client-only input handler send only when the peer accepts that channel:

```java
if (ClientPlayNetworking.isPlayReady(ping)) {
    ClientPlayNetworking.send(ping, new byte[0]);
}
```

On the logical server register the receiving handler once, including for an integrated server if one exists. With split projects place the receiver in the server artifact. For this zero-byte request:

```java
ServerPlayNetworking.registerListener(ping, (ctx, buffer) -> {
    ctx.ensureOnMainThread();
    if (buffer.readableBytes() != 0) return;
    // Use ctx.player() as the sender. Check cooldown, permissions and world state
    // before performing the requested action or broadcasting a result.
});
```

For structured messages this variant supports a `PacketBuffer` listener/writer or `PacketPayload` with matching `read`/`write` methods. Define an explicit wire format, field order, units and bounds. Gate optional server-to-client messages with the server API's per-player channel readiness. Keep presentation-only handlers out of common initialization on dedicated servers.

## Validate and test

- Treat input as a request, not as the final position, player identity, inventory change or permission. Bound sizes *before* allocation; validate indexes, target dimension, loaded chunks, distance and permissions against server state. Limit expensive work and message frequency per sender.
- Use the threading contract of the selected OSL implementation. In the example call `ensureOnMainThread()` before consuming the buffer or doing work that must not be repeated. If a different API schedules work explicitly, extract bounded values before handing off; don't retain a reference-counted buffer across callbacks.
- Test a matched client/server pair, reconnect, an unmodded peer if optional, malformed/truncated messages, and incompatible protocol/mod versions. Diagnose a silent send by checking registration/direction on both sides, listener timing and readiness **before** changing the serializer.

## Common mistakes

- Treating an offline Classic client as if it had multiplayer packets.
- Importing `net.fabricmc.fabric.api.*`, assuming a fixed channel-name length or Netty is vanilla on every historical version.
- Registering the channel on only one side or the server handler only in a dedicated-server initializer when integrated play also needs it.
- Sending before the connection is ready, broadcasting to unmodded clients, or changing a world from a network thread.
