"""
POISED - Core Domain Models
Version 0.1

These classes describe the things POISED manages.
They do not communicate with hardware or a database yet. 
"""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from uuid import UUID, uuid4


#----------------------------
# 1. PLATFORM TYPES
#----------------------------

class PlatformType(Enum):
    """
    Platform types supported by POISED.
    We use Enum because platform types should come from a known list rather than arbitrary text.
    """

    MULTIROTOR = "multirotor"
    FIXED_WING = "fixed_wing"
    VTOL = "vtol"
    ROVER = "rover"
    ROV = "rov"
    AUV = "auv"


    # Research and experimental rocket platforms
    RESEARCH_ROCKET = "research_rocket"




#----------------------------
# 2. DEVICE TYPES
#----------------------------

class DeviceType(Enum):
    """A device is not necessarily a sensor. For example, an onboard computer is a device too."""

    ONBOARD_COMPUTER = "onboard_computer"
    FLIGHT_CONTROLLER = "flight_controller"
    SENSOR = "sensor"
    COMMUNICATIONS = "communications"
    CAMERA = "camera"
    PAYLOAD = "payload"
    OTHER = "other"




#----------------------------
# 3. SENSOR CAPABILITIES
#----------------------------

class SensorCapability(Enum):
    """Describes what a sensor can measure or observe."""


    POSITION = "position"
    ACCELERATION = "acceleration"
    ANGULAR_VELOCITY = "angular_velocity"
    ALTITUDE = "altitude"
    DISTANCE = "distance"
    IMAGE = "image"
    DEPTH = "depth"
    TEMPERATURE = "temperature"
    PRESSURE = "pressure"
    ORIENTATION = "orientation"
    VELOCITY = "velocity"




#----------------------------
# 4. PLATFORM
#----------------------------

@dataclass
class Platform:
    """
    Represents a physical or simulated platform that POISED can manage.
    
    Examples:
    - A drone (multirotor, fixed-wing, VTOL)
    - A rover    
    - A remotely operated vehicle (ROV)
    - An autonomous underwater vehicle (AUV)
    - A research rocket

    Every platform receives a unique ID (UUID) when it is created. This ID is used to identify the platform in the system.
    """

    name: str
    platform_type: PlatformType
    description: str = ""

    # Generate a new unique ID whenever a Platform is created.
    id: UUID = field(default_factory=uuid4)

    # Store reference to devices installed on this platform.
    # A set prevents the same device ID being added twice.
    device_ids: set[UUID] = field(default_factory=set)

    # Record when this object was created.
    created_at: datetime = field(
        default_factory=lambda: datetime.now(timezone.utc)
    )

    def add_device(self, device_id: UUID) -> None:
        """Associate an existing device ID with this platform."""

        self.device_ids.add(device_id)

    def remove_device(self, device_id: UUID) -> None:
        """Remove a device association from this platform."""

        self.device_ids.discard(device_id)




#----------------------------
# 5. DEVICE
#----------------------------


@dataclass
class Device:
    """
    Represents a physical device installed on a platform.

    Examples:
    - Raspberry Pi
    - Jetson computer
    - Flight controller
    - GPS receiver
    - LiDAR
    - Camera
    - Radio modem
    """

    name: str
    device_type: DeviceType

    manufacturer: str = ""
    model: str = ""
    serial_number: str = ""

    # A device can provide multiple sensor capabilities.
    capabilities: set[SensorCapability] = field(
        default_factory=set
    )

    # Every device has its own unique identity.
    id: UUID = field(default_factory=uuid4)




   #----------------------------
   # 6. CONNECTION STATUS 
   #----------------------------


class ConnectionStatus(Enum):
    """Describe the state of a platform's connection to POISED """

    CONNECTED = "connected"
    DISCONNECTED = "disconnected"
    ERROR = "error"
    RECOVERING = "recovering"




#----------------------------
# 7. CONNECTION SESSION
#----------------------------


@dataclass
class ConnectionSession:
    """
    Represents one communication session between a platform and the POISED software.
    A platform can have multiple sessions over its lifetime.
    """

    platform_id: UUID
    onboard_computer_id: UUID

    id: UUID = field(default_factory=uuid4)

    status: ConnectionStatus = ConnectionStatus.CONNECTED

    started_at: datetime = field(
        default_factory=lambda: datetime.now(timezone.utc)
    )

    ended_at: datetime | None = None

    def disconnect(self) -> None:
        """Mark the session as disconnected and record the time."""
        
        self.status = ConnectionStatus.DISCONNECTED
        self.ended_at = datetime.now(timezone.utc)

