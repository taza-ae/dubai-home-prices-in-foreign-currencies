# Dubai home prices in 19 currencies

Multiply each DDSE index by the quarterly mean of daily currency units per dirham. Compare the same quarters using medians and last published exchange rates. The US dollar uses the midpoint assumption of 3.6725 AED per USD.

### Main table · 1,539 rows

Field | Type | Definition
---|---|---
| `segment` | string | DDSE price segment |
| `currency` | string | ISO currency code |
| `quarter` | string | Calendar quarter |
| `days` | integer | Reference dates |
| `dubai_index` | number | Dubai residential price index, 2024 = 100 |
| `local_per_aed` | number | Quarterly mean of daily currency units per dirham |
| `fixed_1m_local` | number | Currency units per AED 1 million |
| `local_index` | number | Converted price index, 2020 Q1 = 100 |
| `aed_yoy_pct` | number | Annual price change in dirhams, % |
| `fx_yoy_pct` | number | Annual change in cost of fixed dirham amount, % |
| `local_yoy_pct` | number | Annual combined change, % |
| `median_yoy_pct` | number | Annual combined change at median conversion rates, % |
| `last_yoy_pct` | number | Annual combined change at last published rates, % |

A blank CSV field or JSON null denotes missing or inapplicable data. [All tables and columns](tables.json) · [Method and definitions](METHOD.md)
