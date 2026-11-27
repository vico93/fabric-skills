package com.example.examplemod.client.hud;

import net.minecraft.client.Minecraft;
import net.minecraft.client.resource.language.I18n;
import net.minecraft.util.math.MathHelper;

import com.example.examplemod.client.config.ExampleConfig;

public final class CoordinatesHud {
	private static String text;
	private static int lastX;
	private static int lastY;
	private static int lastZ;

	private CoordinatesHud() {
	}

	public static void tick(Minecraft client) {
		if (client.player == null || !ExampleConfig.get().hudEnabled) {
			text = null;
			return;
		}

		int x = MathHelper.floor(client.player.x);
		// In this version the local player's y includes an eye-height offset; use their feet.
		int y = MathHelper.floor(client.player.shape.minY);
		int z = MathHelper.floor(client.player.z);
		if (text == null || x != lastX || y != lastY || z != lastZ) {
			text = I18n.translate("hud.examplemod.coordinates", x, y, z);
			lastX = x;
			lastY = y;
			lastZ = z;
		}
	}

	public static void draw(Minecraft client) {
		ExampleConfig config = ExampleConfig.get();
		if (text != null && config.hudEnabled && client.player != null && !client.options.hideGui) {
			client.textRenderer.drawWithShadow(text, config.hudX, config.hudY, config.textColor);
		}
	}
}
