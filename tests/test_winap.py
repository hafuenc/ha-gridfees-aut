"""Check published seasonal prices, pending components and regional switches."""

from datetime import datetime, timezone
from decimal import Decimal
from pathlib import Path
import sys
import unittest
from zoneinfo import ZoneInfo

INTEGRATION = Path(__file__).resolve().parents[1] / "custom_components/gridfees_aut"
sys.path.insert(0, str(INTEGRATION))
from calculator import TariffCalculator, TariffProfile  # noqa: E402

VIENNA = ZoneInfo("Europe/Vienna")


def local(value: str) -> datetime:
    return datetime.fromisoformat(value).replace(tzinfo=VIENNA)


class WinapTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.calculator = TariffCalculator.from_file(INTEGRATION / "tariffs.json")

    def test_retired_simulation_is_ignored(self) -> None:
        profile = TariffProfile.from_config({
            "region": "STMK", "supply_type": "grid", "household": False,
            "snap_eligible": False, "simulate_winap": True,
        })
        self.assertEqual(profile, TariffProfile("STMK", household=False, snap_eligible=False))
        self.assertNotIn("simulate_winap", profile.as_config())
        price = self.calculator.calculate(local("2026-10-15T23:00"), profile)
        self.assertFalse(price.winap_active)
        self.assertEqual(price.grid_usage, Decimal("0.0882"))

    def test_published_winter_price_starts_at_23_on_1_october(self) -> None:
        for moment, expected in (
            ("2026-10-01T23:00", False),
            ("2027-01-15T23:00", False),
            ("2027-09-30T23:00", False),
            ("2027-10-01T00:00", False),
            ("2027-10-01T22:59:59", False),
            ("2027-10-01T23:00", True),
            ("2027-10-02T00:00", True),
            ("2027-10-02T04:59:59", True),
            ("2027-10-02T05:00", False),
        ):
            with self.subTest(moment=moment):
                price = self.calculator.calculate(local(moment), TariffProfile("STMK"))
                self.assertEqual(price.winap_active, expected)
                self.assertFalse(price.snap_active)
                if moment.startswith("2027"):
                    self.assertEqual(price.grid_usage, Decimal("0.0663" if expected else "0.0829"))

    def test_ineligible_supply_keeps_normal_usage_rate(self) -> None:
        moment = local("2027-10-15T23:00")
        for profile, usage in (
            (TariffProfile("STMK", snap_eligible=False), "0.0829"),
            (TariffProfile("STMK", "eeg_local"), "0.0423"),
            (TariffProfile("STMK", "eeg_regional"), "0.0647"),
        ):
            with self.subTest(profile=profile):
                price = self.calculator.calculate(moment, profile)
                self.assertFalse(price.winap_active)
                self.assertEqual(price.grid_usage, Decimal(usage))

    def test_winter_clock_change_keeps_both_repeated_hours(self) -> None:
        rows = list(self.calculator.series(
            local("2027-10-30T23:00"), local("2027-10-31T05:00"), TariffProfile("STMK"), 60
        ))
        self.assertEqual(len(rows), 7)
        self.assertTrue(all(price.winap_active for _, price in rows))
        self.assertEqual(len({moment.astimezone(timezone.utc) for moment, _ in rows}), 7)

    def test_regional_capacity_prices_and_usage_switch_together(self) -> None:
        for region, before, after, before_rate, after_rate, first, above in (
            ("KTN", "2027-06-30T23:59", "2027-07-01T00:00", "0.1052", "0.0779", "3.51", "5.27"),
            ("KLAGENFURT", "2027-06-30T23:59", "2027-07-01T00:00", "0.0626", "0.0568", "2.50", "3.75"),
            ("SBG", "2027-09-30T23:59", "2027-10-01T00:00", "0.0640", "0.0518", "2.10", "3.15"),
        ):
            with self.subTest(region=region):
                old = self.calculator.calculate(local(before), TariffProfile(region))
                new = self.calculator.calculate(local(after), TariffProfile(region))
                self.assertEqual((old.grid_usage, new.grid_usage), tuple(map(Decimal, (before_rate, after_rate))))
                self.assertEqual(old.grid_loss, new.grid_loss)
                self.assertIsNone(old.capacity_first_10_kw)
                self.assertIsNone(old.capacity_above_10_kw)
                self.assertEqual(new.capacity_first_10_kw, Decimal(first))
                self.assertEqual(new.capacity_above_10_kw, Decimal(above))
                eeg = self.calculator.calculate(local(after), TariffProfile(region, "eeg_local"))
                self.assertIsNone(eeg.capacity_first_10_kw)
        for region in self.calculator.regions - {"KTN", "KLAGENFURT", "SBG"}:
            price = self.calculator.calculate(local("2027-12-31T12:00"), TariffProfile(region))
            self.assertIsNone(price.capacity_first_10_kw)
            self.assertIsNone(price.capacity_above_10_kw)

    def test_known_components_keep_their_rates_while_contribution_is_pending(self) -> None:
        moment = local("2027-10-01T23:00")
        for household in (True, False):
            with self.subTest(household=household):
                price = self.calculator.calculate(moment, TariffProfile("SBG", household=household))
                self.assertEqual(price.grid_usage, Decimal("0.0414"))
                self.assertEqual(price.grid_loss, Decimal("0.00494"))
                self.assertEqual(price.electricity_tax, Decimal("0.015"))
                self.assertIsNone(price.renewable_support_usage)
                self.assertIsNone(price.renewable_support_loss)
                self.assertIsNone(price.total)
        eeg = self.calculator.calculate(moment, TariffProfile("STMK", "eeg_local"))
        self.assertEqual(eeg.renewable_support_usage, 0)
        self.assertEqual(eeg.renewable_support_loss, 0)
        self.assertEqual(eeg.total, Decimal("0.04576"))
