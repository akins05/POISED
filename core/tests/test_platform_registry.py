"""Tests for the PlatformRegistry class."""

import pytest

from core.domain.models import(
    Platform,
    PlatformType,
    Device,
    DeviceType,
    SensorCapability,
)

from core.registry.platform_registry import PlatformRegistry


#----------------------------
# HELPER FUNCTIONS
#----------------------------

def create_rocket():
    """Create a sample research rocket platform.
    We use a fresh rocket for each test.
    """

    return Platform(
        name="Airhubit Research Rocket 001",
        platform_type=PlatformType.RESEARCH_ROCKET,
        description="Experimental research platform."
    )

    
def create_pressure_sensor():
    """Create a simple pressure sensor for testing"""

    return Device(
        name="Pressure Sensor",
        device_type=DeviceType.SENSOR,
        manufacturer="Cisco",
        model="Pressure Sensor 001",
        capabilities={
            SensorCapability.PRESSURE,
            SensorCapability.ALTITUDE,
        }
    )




    #----------------------------
    # TEST 1: REGISTER A PLATFORM
    #----------------------------


    def test_registry_platform():

        registry = PlatformRegistry()
        