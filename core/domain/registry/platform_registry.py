"""
POISED - Platform Registry

The platform registry manages platform and device records.
For now, records are stored in Python dictionaries.
"""

from uuid import UUID

from core.domain.models import Device, Platform


class PlatformRegistry:
    def __init__(self):
        self._platforms: dict[UUID, Platform] = {}
        self._devices: dict[UUID, Device] = {}

    # Platform management

    def register_platform(self, platform: Platform) -> None:
        """Add a platform to the registry."""

        if platform.id in self._platforms:
            raise ValueError("Platform is already registered.")

        self._platforms[platform.id] = platform

    def get_platform(self, platform_id: UUID) -> Platform:
        """Retrieve a platform using its unique ID."""

        if platform_id not in self._platforms:
            raise KeyError("Platform not found.")

        return self._platforms[platform_id]

    def get_all_platforms(self) -> list[Platform]:
        """Return all registered platforms as a list."""

        return list(self._platforms.values())

    def remove_platforms(self, platform_id: UUID) -> None:
        """Remove a platform from the registry."""

        if platform_id not in self._platforms:
            raise KeyError("Platform not found.")

        del self._platforms[platform_id]

    # Device management

    def register_device(self, device: Device) -> None:
        """Register a device independently of any platform."""

        if device.id in self._devices:
            raise ValueError("Device is already registered.")

        self._devices[device.id] = device

    def get_device(self, device_id: UUID) -> Device:
        """Retrieve a device using its unique ID."""

        if device_id not in self._devices:
            raise KeyError("Device not found.")

        return self._devices[device_id]

    # Platform-device association

    def attach_device(
        self,
        platform_id: UUID,
        device_id: UUID,
    ) -> None:
        """Associate a registered device with a registered platform."""

        platform = self.get_platform(platform_id)
        device = self.get_device(device_id)

        if device_id in platform.device_ids:
            raise ValueError("Device is already attached.")

        platform.add_device(device.id)

    def detach_device(
        self,
        platform_id: UUID,
        device_id: UUID,
    ) -> None:
        """Remove a device association from a platform."""

        platform = self.get_platform(platform_id)
        device = self.get_device(device_id)

        if device_id not in platform.device_ids:
            raise ValueError("Device is not attached to this platform.")

        platform.remove_device(device.id)
