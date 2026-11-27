package com.example.examplemod.client;

import org.lwjgl.input.Keyboard;

import net.minecraft.client.Minecraft;
import net.minecraft.client.options.KeyBinding;
import net.minecraft.client.resource.language.I18n;
import net.ornithemc.osl.entrypoints.api.client.ClientModInitializer;
import net.ornithemc.osl.keybinds.api.KeybindEvents;
import net.ornithemc.osl.keybinds.api.KeybindRegistry;
import net.ornithemc.osl.lifecycle.api.client.MinecraftClientEvents;

import com.example.examplemod.client.config.ExampleConfig;
import com.example.examplemod.client.hud.CoordinatesHud;

public final class ExampleModClient implements ClientModInitializer {
	private KeyBinding toggleHudKey;

	@Override
	public void initClient() {
		ExampleConfig.load();
		KeybindEvents.REGISTER_KEYBINDS.register(() -> {
			toggleHudKey = KeybindRegistry.register("key.examplemod.toggle_hud", Keyboard.KEY_H, "key.category.examplemod.main");
		});
		MinecraftClientEvents.TICK_END.register(this::tick);
	}

	private void tick(Minecraft client) {
		while (toggleHudKey != null && toggleHudKey.consumeClick()) {
			ExampleConfig config = ExampleConfig.get();
			config.hudEnabled = !config.hudEnabled;
			ExampleConfig.save();
			if (client.player != null) {
				String key = config.hudEnabled ? "message.examplemod.hud_enabled" : "message.examplemod.hud_disabled";
				client.gui.setOverlayMessage(I18n.translate(key), false);
			}
		}
		CoordinatesHud.tick(client);
	}
}
