"""Net price sensors for Austrian variable grid fees and levies."""

from decimal import Decimal
from typing import Any

from homeassistant.components.sensor import (
    SensorEntity,
    SensorEntityDescription,
    SensorStateClass,
)
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from . import GridfeesConfigEntry
from .const import SUPPLY_GRID
from .coordinator import GridfeesCoordinator
from .entity import GridfeesEntity

PARALLEL_UPDATES = 0
SENSOR_KEYS = (
    "total",
    "grid_usage",
    "grid_loss",
    "electricity_tax",
    "renewable_support_usage",
    "renewable_support_loss",
)
CAPACITY_KEYS = ("capacity_first_10_kw", "capacity_above_10_kw")


async def async_setup_entry(
    hass: HomeAssistant,
    entry: GridfeesConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Create sensors sharing the same calculated snapshot."""
    coordinator = entry.runtime_data
    keys = SENSOR_KEYS
    if coordinator.profile.supply_type == SUPPLY_GRID:
        keys += CAPACITY_KEYS
    async_add_entities(GridfeesPriceSensor(coordinator, key) for key in keys)


class GridfeesPriceSensor(GridfeesEntity, SensorEntity):
    """A unit price, rather than an accumulated monetary amount."""

    _unrecorded_attributes = frozenset(
        {
            "data",
            "forecast_start",
            "forecast_end",
            "forecast_hours",
            "forecast_interval_mode",
            "forecast_timezone",
            "forecast_complete",
            "tariff_timezone",
        }
    )

    def __init__(self, coordinator: GridfeesCoordinator, key: str) -> None:
        """Use measurement statistics and preserve the full underlying precision."""
        super().__init__(coordinator, key)
        capacity = key in CAPACITY_KEYS
        self.entity_description = SensorEntityDescription(
            key=key,
            translation_key=key,
            native_unit_of_measurement="EUR/kW" if capacity else "EUR/kWh",
            state_class=SensorStateClass.MEASUREMENT,
            suggested_display_precision=2 if capacity else 5,
            icon="mdi:cash",
            entity_registry_enabled_default=key == "total",
        )
        if capacity:
            self._attr_extra_state_attributes["billing_period"] = "month"

    @property
    def available(self) -> bool:
        """Make monthly capacity rates available from the regional switch date."""
        return super().available and (
            self.entity_description.key not in CAPACITY_KEYS or self.native_value is not None
        )

    @property
    def native_value(self) -> Decimal | None:
        """Return the cached fee component or the combined total."""
        if self.coordinator.data is None or self.coordinator.data.current is None:
            return None
        return getattr(self.coordinator.data.current, self.entity_description.key)

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        """Expose a seven-day forecast only on Total grid fees."""
        attributes = dict(self._attr_extra_state_attributes)
        key = self.entity_description.key
        if key in CAPACITY_KEYS:
            return attributes
        current = self.coordinator.data.current if self.coordinator.data else None
        if current is None:
            attributes["pricing_mode"] = None
        elif getattr(current, key) is None:
            attributes["pricing_mode"] = "renewable_support_pending"
        else:
            attributes["pricing_mode"] = "published_tariffs"
        if key == "total" and self.coordinator.data is not None:
            attributes.update(self.coordinator.data.forecast_attributes())
        return attributes
