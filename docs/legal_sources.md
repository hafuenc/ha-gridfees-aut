# Legal sources

This document identifies the legal texts and dated versions used for the
supported 2022–2027 tariff dataset. Official German names are retained for grid
areas, taxes, contributions, and fee components.

## Systemnutzungsentgelte-Verordnung 2018 (SNE-V 2018)

Relevant provisions:

- § 2: definitions, including Arbeitspreis (AP) and Sommer-Nieder-Arbeitspreis (SNAP).
- § 5 Abs. 1: Netznutzungsentgelt tables; the integration covers Netzebene 7,
  non-metered capacity, single tariff (bb).
- § 5 Abs. 1a: reductions for allocated local and regional EEG energy.
- § 5 Abs. 1b: SNAP rates and eligibility in the 2026 version.
- § 6: Netzverlustentgelt tables.

| Consolidated version | Use in the dataset |
| --- | --- |
| [2022-01-01](https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=20010107&FassungVom=2022-01-01) | 2022 grid usage and loss rates |
| [2023-01-01](https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=20010107&FassungVom=2023-01-01) | Initial 2023 grid usage and loss rates |
| [2023-03-01](https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=20010107&FassungVom=2023-03-01) | March 2023 grid loss rate change |
| [2024-01-01](https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=20010107&FassungVom=2024-01-01) | 2024 grid usage and loss rates |
| [2025-01-01](https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=20010107&FassungVom=2025-01-01) | 2025 grid usage and loss rates |
| [2026-01-01](https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=20010107&FassungVom=2026-01-01) | 2026 grid usage and loss rates |
| [2026-04-01](https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=20010107&FassungVom=2026-04-01) | 2026 consolidated version including SNAP |

Grid area labels follow the ordinance: Burgenland, Kärnten, Klagenfurt,
Niederösterreich, Oberösterreich, Linz, Salzburg, Steiermark, Graz, Tirol,
Innsbruck, Vorarlberg, Wien, and Kleinwalsertal.

## Systemnutzungsentgelte-Grundsatzverordnung (SNE-G-V)

- [SNE-G-V, BGBl. II Nr. 299/2026](https://ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2026_II_299/BGBLA_2026_II_299.html), issued 12 October 2026.
- § 6 Abs. 2: separate monthly capacity rates for the first 10 kW of billable
  demand and for the portion above 10 kW.
- § 32 Abs. 4: WiNAP first applies to the period beginning 1 October 2027.
- [BGBl. II Nr. 372/2026](https://www.ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2026_II_372/BGBLA_2026_II_372.html)
  amends the transition schedule in §§ 6 and 7.

## Systemnutzungsentgelte-Tarife-Verordnung 2027 (SNE-T-V 2027)

[SNE-T-V 2027, BGBl. II Nr. 381/2026](https://www.ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2026_II_381/BGBLA_2026_II_381.html),
issued 22 December 2026 and applies from 1 January 2027.

- § 2 Abs. 1 Z 5 and 7 define SNAP and WiNAP. The integration uses the published
  SNE-T-V cutoff of 30 March for the final possible WiNAP night start. § 7 Abs. 4
  SNE-G-V describes the winter period through 31 March. The 2027 dataset ends
  on 31 December 2027.
- § 5 Abs. 1 Z 6 gives transitional usage prices for all 14 regions. The
  integration uses the row for non-metered demand. § 5 Abs. 2 gives the
  replacement usage and capacity rates for Kärnten and Klagenfurt from 1 July,
  and Salzburg from 1 October 2027.
- § 9 gives 49% and 22% usage reductions for qualifying local and regional
  allocated community energy on Netzebene 7. The remaining proportions are
  0.51 and 0.78. § 11 lit. b gives the grid loss rate by grid area and level.

## Erneuerbaren-Förderbeitrag

- [Erneuerbaren-Förderbeitragsverordnung 2025, BGBl. II Nr. 419/2024](https://www.ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2024_II_419/BGBLA_2024_II_419.html).
- [Erneuerbaren-Förderbeitragsverordnung 2026, BGBl. II Nr. 301/2025](https://www.ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2025_II_301/BGBLA_2025_II_301.html).

For each year, § 2 Abs. 2 and 3 provide the Netznutzungsentgelt and
Netzverlustentgelt contribution components. The integration includes the
variable Arbeitspreis components for Netzebene 7 bb, not the fixed components.

For 2027, the dataset models both variable components as 0 EUR/kWh for all
grid areas. This assumption follows the ministry's announcement in the
[BMWET Jahresbilanz 2026, page 12](https://www.bmwet.gv.at/dam/jcr%3A52b259c5-07f5-4bf0-9213-3c1549c42287/26%2012%2023%20BMWET%20Jahresbilanz%20Kyjiw%20und%20Barrierefreiheit_261223.pdf#page=12).
The [Parliament update of 29 December 2026](https://www.parlament.gv.at/aktuelles/pk/jahr_2026/pk1290)
still listed the implementing regulation as pending. Check the final regulation
before using these figures for billing. The exemption in § 75 Abs. 5 EAG
applies separately to qualifying EEG energy.

## Elektrizitätsabgabegesetz (ElAbgG)

Relevant provisions:

- § 1: taxable transactions and tax territory; Abs. 3 is relevant to Kleinwalsertal.
- § 2: exemptions, including qualifying EEG energy.
- § 4: tax base and rates.
- § 7: effective dates and temporary rates; Abs. 16 includes the 2026 household rule.

Dated consolidated texts:

- [ElAbgG, 2022-01-01](https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10005027&FassungVom=2022-01-01).
- [ElAbgG, 2022-05-01](https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10005027&FassungVom=2022-05-01).
- [ElAbgG, 2025-01-01](https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10005027&FassungVom=2025-01-01).
- [ElAbgG, 2026-04-01](https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10005027&FassungVom=2026-04-01).
- [ElAbgG, consolidated text](https://ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10005027).
  The temporary § 7 Abs. 16 rates expire at the end of 2026. From 2027 the
  standard taxable rate in § 4 Abs. 2 is 0.015 EUR/kWh.

For the 2026 household rate, § 7 Abs. 16 ElAbgG refers to eligible natural persons
under [§ 4 Abs. 1 Stromkostenzuschussgesetz (SKZG)](https://www.ris.bka.gv.at/eli/bgbl/i/2022/156/P4/NOR40250760).
[Anlage I to § 4 SKZG](https://ris.bka.gv.at/eli/bgbl/i/2022/156/ANL1/NOR40250766)
lists the eligible standard load profiles H0, HA, and HF. These eligibility criteria
are selected by the user, not checked by the integration.

The household rate is not a tax exemption and is selected only for regular grid
supply. Local and regional EEG profiles automatically apply § 2 Abs. 1 Z 4 ElAbgG
to allocated, qualifying renewable energy consumed within the community. There
is no exemption switch. The model assumes fulfilled allocation, evidence, and
procedural requirements; before July 2022, qualifying photovoltaic generation is
assumed for historical EEG calculations. Residual supplier energy uses a separate
regular grid supply profile and does not inherit the EEG exemption.

On upgrade to 0.5.0, retired EEG exemption choices are removed. Regular grid
supply retains its household and SNAP choices.

## Erneuerbaren-Ausbau-Gesetz (EAG)

- [EAG, consolidated version of 2026-04-01](https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=20011619&FassungVom=2026-04-01).
- § 75: Erneuerbaren-Förderbeitrag; Abs. 5 is relevant to the EEG exemption.

## Scope

The main sensors represent variable net prices per kWh. Two optional sensors
provide the net monthly capacity tariff rates in EUR/kW after the regional
switch. Fixed charges, metering charges, Erneuerbaren-Förderpauschale, local
levies, biomass subsidies, the energy purchase price, VAT and foreign taxes
are outside the EUR/kWh total. Date bounds apply to every rate.
