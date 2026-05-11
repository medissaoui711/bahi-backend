from dataclasses import dataclass

from app.config import settings


@dataclass(frozen=True)
class MqttConfig:
    host: str = settings.mqtt_broker_host
    port: int = settings.mqtt_broker_port


class MqttClient:
    def __init__(self, config: MqttConfig | None = None) -> None:
        self.config = config or MqttConfig()

    async def publish(self, topic: str, payload: str) -> None:
        # Hook a real MQTT client here when device messaging is enabled.
        _ = (topic, payload, self.config)
