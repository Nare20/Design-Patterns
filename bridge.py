"""Bridge: remote controls and devices can vary independently."""

from typing import Protocol


class Device(Protocol):
    def set_volume(self, level: int) -> None: ...


class TV:
    def set_volume(self, level: int) -> None:
        print(f"TV volume = {level}%")


class Radio:
    def set_volume(self, level: int) -> None:
        print(f"Radio volume = {level}%")


class Remote:
    def __init__(self, device: Device):
        self.device = device

    def change_volume(self, level: int) -> None:
        self.device.set_volume(max(0, min(level, 100)))


class AdvancedRemote(Remote):
    def mute(self) -> None:
        self.change_volume(0)


if __name__ == "__main__":
    for device in (TV(), Radio()):
        Remote(device).change_volume(40)
        AdvancedRemote(device).mute()
