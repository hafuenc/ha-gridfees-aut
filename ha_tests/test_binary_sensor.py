"""Check the winter status entity against actual tariff snapshots."""

from datetime import datetime
from decimal import Decimal
from pathlib import Path
from types import SimpleNamespace
import unittest
from unittest.mock import MagicMock
from zoneinfo import ZoneInfo

from custom_components.gridfees_aut.binary_sensor import (
    GridfeesWinapSensor,
    async_setup_entry,
)
from custom_components.gridfees_aut.calculator import TariffCalculator, TariffProfile
from custom_components.gridfees_aut.sensor import GridfeesPriceSensor

DATASET = Path(__file__).resolve().parents[1] / 'custom_components/gridfees_aut/tariffs.json'
VIENNA = ZoneInfo('Europe/Vienna')


class BinarySensorTests(unittest.IsolatedAsyncioTestCase):
    def coordinator(self, moment, enabled=True, supply='grid', region='STMK'):
        calculator = TariffCalculator.from_file(DATASET)
        profile = TariffProfile(region, supply, snap_eligible=enabled)
        return SimpleNamespace(
            entry=SimpleNamespace(entry_id='existing-profile-id'),
            profile=profile,
            calculator=calculator,
            data=calculator.snapshot(datetime.fromisoformat(moment).replace(tzinfo=VIENNA),profile),
            last_update_success=True,
        )

    async def test_both_indicators_registered_enabled_with_distinct_stable_ids(self):
        coordinator = self.coordinator('2027-10-15T23:00')
        add = MagicMock()
        await async_setup_entry(MagicMock(),SimpleNamespace(runtime_data=coordinator),add)
        sensors = add.call_args.args[0]
        self.assertEqual([s.unique_id for s in sensors],[
            'existing-profile-id_snap_active','existing-profile-id_winap_active',
        ])
        self.assertTrue(all(s.entity_registry_enabled_default for s in sensors))
        self.assertEqual([s.is_on for s in sensors],[False,True])

    async def test_winter_state_follows_setting_window_and_supply_type(self):
        for moment,enabled,supply,expected in (
            ('2026-10-15T23:00',True,'grid',False),
            ('2027-10-15T23:00',True,'grid',True),
            ('2027-10-16T04:59',True,'grid',True),
            ('2027-10-16T05:00',True,'grid',False),
            ('2027-10-15T23:00',False,'grid',False),
            ('2027-07-15T12:00',True,'grid',False),
            ('2027-10-15T23:00',True,'eeg_local',False),
            ('2027-10-15T23:00',True,'eeg_regional',False),
        ):
            with self.subTest(moment=moment,enabled=enabled,supply=supply):
                sensor = GridfeesWinapSensor(self.coordinator(moment,enabled,supply))
                self.assertEqual(sensor.is_on,expected)
                self.assertTrue(sensor.available)

    async def test_unsupported_rates_and_failed_updates_are_unavailable(self):
        coordinator = self.coordinator('2028-01-01T01:00')
        sensor = GridfeesWinapSensor(coordinator)
        self.assertIsNone(sensor.is_on)
        self.assertFalse(sensor.available)
        coordinator.data = None
        self.assertIsNone(sensor.is_on)
        self.assertFalse(sensor.available)
        coordinator = self.coordinator('2026-10-15T23:00')
        coordinator.last_update_success = False
        self.assertFalse(GridfeesWinapSensor(coordinator).available)

    def test_capacity_sensor_defaults_and_availability_follow_the_switch(self):
        before = self.coordinator('2027-06-30T23:00', region='KTN')
        after = self.coordinator('2027-07-01T00:00', region='KTN')
        for key, price in (('capacity_first_10_kw', '3.51'), ('capacity_above_10_kw', '5.27')):
            with self.subTest(key=key):
                self.assertFalse(GridfeesPriceSensor(before, key).available)
                sensor = GridfeesPriceSensor(after, key)
                self.assertTrue(sensor.available)
                self.assertFalse(sensor.entity_registry_enabled_default)
                self.assertEqual(sensor.native_unit_of_measurement, 'EUR/kW')
                self.assertEqual(sensor.native_value, Decimal(price))
                self.assertEqual(sensor.extra_state_attributes['billing_period'], 'month')

    def test_pending_total_is_unknown_and_keeps_forecast_attributes(self):
        coordinator = self.coordinator('2027-01-01T00:00')
        total = GridfeesPriceSensor(coordinator, 'total')
        self.assertTrue(total.available)
        self.assertIsNone(total.native_value)
        self.assertFalse(total.extra_state_attributes['forecast_complete'])
        self.assertEqual(total.extra_state_attributes['pricing_mode'], 'renewable_support_pending')
        usage = GridfeesPriceSensor(coordinator, 'grid_usage')
        self.assertEqual(usage.native_value, Decimal('0.0829'))
        self.assertEqual(usage.extra_state_attributes['pricing_mode'], 'published_tariffs')
