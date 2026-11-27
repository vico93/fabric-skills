package com.example.examplemod.client.mixin;

import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

import net.minecraft.client.Minecraft;
import net.minecraft.client.gui.GameGui;

import com.example.examplemod.client.hud.CoordinatesHud;

@Mixin(GameGui.class)
public abstract class GameGuiMixin {
	@Inject(method = "render(FZII)V", at = @At("RETURN"))
	private void examplemod$drawCoordinates(CallbackInfo ci) {
		CoordinatesHud.draw(Minecraft.getInstance());
	}
}
