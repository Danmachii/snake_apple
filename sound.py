from __future__ import annotations

import array
import math
import pygame

from config import AUDIO_BUFFER_SIZE, AUDIO_CHANNELS, AUDIO_SAMPLE_RATE


class SoundManager:
    """Synthesizes lightweight procedural sound effects and manages mute state."""

    def __init__(self) -> None:
        self.is_muted: bool = False
        self._is_ready: bool = False
        self._sounds: dict[str, pygame.mixer.Sound] = {}
        self._init_mixer()

    def _init_mixer(self) -> None:
        try:
            if not pygame.mixer.get_init():
                pygame.mixer.init(
                    frequency=AUDIO_SAMPLE_RATE,
                    size=-16,
                    channels=AUDIO_CHANNELS,
                    buffer=AUDIO_BUFFER_SIZE,
                )
            self._sounds = {
                "eat": self._build_eat_sound(),
                "turn": self._build_turn_sound(),
                "game_over": self._build_game_over_sound(),
            }
            self._is_ready = True
        except pygame.error:
            # Allow the game to run silently if no audio device is available.
            self._is_ready = False

    def toggle_mute(self) -> bool:
        self.is_muted = not self.is_muted
        return self.is_muted

    def play_eat(self) -> None:
        self._play("eat")

    def play_turn(self) -> None:
        self._play("turn")

    def play_game_over(self) -> None:
        self._play("game_over")

    def _play(self, name: str) -> None:
        if self.is_muted or not self._is_ready:
            return
        sound = self._sounds.get(name)
        if sound is not None:
            sound.play()

    def _build_eat_sound(self) -> pygame.mixer.Sound:
        part_one = self._synthesize_sweep(520.0, 660.0, 0.065, volume=0.32)
        part_two = self._synthesize_sweep(680.0, 880.0, 0.09, volume=0.34)
        samples = array.array("h", part_one)
        samples.extend(part_two)
        return pygame.mixer.Sound(buffer=samples.tobytes())

    def _build_turn_sound(self) -> pygame.mixer.Sound:
        samples = self._synthesize_sweep(250.0, 330.0, 0.04, volume=0.14)
        return pygame.mixer.Sound(buffer=samples.tobytes())

    def _build_game_over_sound(self) -> pygame.mixer.Sound:
        part_one = self._synthesize_sweep(340.0, 260.0, 0.12, volume=0.30)
        part_two = self._synthesize_sweep(240.0, 130.0, 0.24, volume=0.32)
        samples = array.array("h", part_one)
        samples.extend(part_two)
        return pygame.mixer.Sound(buffer=samples.tobytes())

    def _synthesize_sweep(
        self,
        start_freq: float,
        end_freq: float,
        duration_sec: float,
        volume: float,
    ) -> array.array:
        total_samples = max(1, int(AUDIO_SAMPLE_RATE * duration_sec))
        samples = array.array("h")
        phase = 0.0
        max_amplitude = int(32767 * volume)

        for index in range(total_samples):
            progress = index / total_samples
            freq = start_freq + (end_freq - start_freq) * progress
            phase += 2.0 * math.pi * freq / AUDIO_SAMPLE_RATE

            # Smooth attack and release envelope prevents audible clicks.
            attack = min(1.0, progress / 0.12) if progress < 0.12 else 1.0
            decay = (1.0 - progress) ** 1.4
            envelope = attack * decay

            value = int(math.sin(phase) * max_amplitude * envelope)
            samples.append(max(-32768, min(32767, value)))

        return samples
