
from core.domain.models import (
    Platform,
    PlatformType,
    Device,
    DeviceType,
    SensorCapability,
    ConnectionSession,
)

from core.registry.platform_registry import PlatformRegistry


# =================================================
# 1. CREATE THE REGISTRY
# =================================================

registry = PlatformRegistry()


# =================================================
# 2. CREATE A RESEARCH ROCKET
# =================================================

rocket = Platform(
    name="Airhubit Research Rocket 001",
    platform_type=PlatformType.RESEARCH_ROCKET,
    description="Experimental research platform."
)


# =================================================
# 3. CREATE ITS DEVICES
# =================================================

computer = Device(
    name="Onboard Computer",
    device_type=DeviceType.ONBOARD_COMPUTER,
    manufacturer="Raspberry Pi",
    model="Raspberry Pi 4"
)

pressure_sensor = Device(
    name="Pressure Sensor",
    device_type=DeviceType.SENSOR,
    manufacturer="Example Manufacturer",
    model="Pressure Sensor 001",
    capabilities={
        SensorCapability.PRESSURE,
        SensorCapability.ALTITUDE,
    }
)


# =================================================
# 4. REGISTER THE PLATFORM AND DEVICES
# =================================================

registry.register_platform(rocket)

registry.register_device(computer)
registry.register_device(pressure_sensor)


# =================================================
# 5. ATTACH DEVICES TO THE ROCKET
# =================================================

registry.attach_device(rocket.id, computer.id)

registry.attach_device(rocket.id, pressure_sensor.id)


# =================================================
# 6. RETRIEVE THE ROCKET
# =================================================

registered_rocket = registry.get_platform(rocket.id)


# =================================================
# 7. DISPLAY INFORMATION
# =================================================

print("\nPOISED PLATFORM REGISTRY")
print("========================")

print("\nREGISTERED PLATFORMS:")

for platform in registry.get_all_platforms():

    print("\nPlatform:", platform.name)
    print("Type:", platform.platform_type.value)
    print("ID:", platform.id)

    print("\nInstalled devices:")

    for device_id in platform.device_ids:

        device = registry.get_device(device_id)

        print(" -", device.name)
        print("   Type:", device.device_type.value)
        print("   ID:", device.id)


# =================================================
# 8. CREATE A CONNECTION SESSION
# =================================================

session = ConnectionSession(
    platform_id=registered_rocket.id,
    onboard_computer_id=computer.id
)

print("\nCONNECTION SESSION")
print("==================")

print("Session ID:", session.id)
print("Status:", session.status.value)
