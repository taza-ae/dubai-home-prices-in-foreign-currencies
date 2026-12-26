# How Taza translates the Dubai residential price index

## Inputs and scope

- [DDSE residential price index, base 2024 = 100](https://data.dubai/), Dubai Data statistics table 878458285, from Dubai Land Department records. Frozen [CSV](inputs/rppi.csv) from [Taza’s source archive](https://github.com/taza-ae/dubai-official-indices/blob/b62835356dadf3fa8215a5c6a2e53d41ebbc6532/sources/residential_price_index_base2024.csv). Use the General, Flats and Villas series independently.
- [ECB reference rates](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/index.en.html), [official historical archive](https://www.ecb.europa.eu/stats/eurofxref/eurofxref-hist.zip). The unedited [snapshot](inputs/eurofxref-hist.zip) ends 24 December 2026. Filter to the 27 complete price quarters from 2020 Q1 to 2026 Q3. All selected currencies have values on the same 1,729 dates. No weekend, holiday or interpolated observations. The source may be revised.
- [CBUAE domestic market operations](https://centralbank.ae/en/our-operations/monetary-policy-and-domestic-markets/domestic-market-operations/). Model a constant rate of 3.6725 AED to 1 USD, midway between 3.672 and 3.673. Retail quotes differ.

## Denominators

On each date let C and U be local currency units and US dollars per euro. The cost of one dirham is C / (U × 3.6725) in that currency. For EUR, C = 1. For USD, the daily ratio is fixed at 1 / 3.6725. For AED the factor is one. Compute ratios before averaging. Use the arithmetic mean of the daily factors in each quarter. The sensitivity checks replace that mean with the median or the last published daily rate in both periods.

The cost ratio equals the index ratio times the conversion factor ratio. Thus the combined percentage change is the sum of the two percentage changes plus their product divided by 100. A change in the magnitude of an index is not a cash yield. There are no deductions for tax, actual bank terms or acquisition expenses. The study is descriptive.

## Tables

- [data.csv](data.csv) has a row per segment, currency and quarter. The [field guide](DATA-DICTIONARY.md) defines the columns. A missing annual change means there is no quarter a year earlier. All three segments share the currency-only columns.
- [intervals.csv](intervals.csv) has every ordered pair with start earlier than end, exactly 351 per segment and currency. `aed_pct` and `fx_pct` are the index change in AED and cost of a fixed AED amount. `interaction_pp` is the product term, in percentage points. `local_pct`, `median_pct` and `last_pct` are joint changes. `opposite` is 1 for strictly opposite signs relative to the dirham change. `opposite_all` additionally requires agreement on the reversal under both sensitivity tests. Zero counts as neither direction. Signs use unrounded calculations.
- [directions.csv](directions.csv) counts all comparisons and separately the 23 windows of exactly four quarters. Suffix `_all` denotes agreement under three conventions. Windows overlap.

## Rebuild

Run `python3 build.py --check`, `python3 figures.py --check` and `python3 notebook.py`. The scripts use Python 3.9+ with the standard library only. Omit the check flag to regenerate the output. The source archives are checksum-locked. Reference exchange rates are for information only. The currency calculations are Taza’s own. See [NOTICE.md](NOTICE.md) for reuse terms.
