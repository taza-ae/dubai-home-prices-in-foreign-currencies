<p align="center"><a href="https://taza.ae/research/studies/dubai-home-prices-in-foreign-currencies/?utm_source=github&utm_medium=referral&utm_campaign=dubai-home-prices-in-foreign-currencies&utm_content=cover"><img src="cover.jpg" alt="Dubai’s residential price index rose 0.31% in dirhams in the year to Q3 2026. The same index rose 9.80% in Indian rupees and fell 7.07% in Australian dollars." width="100%"></a></p>

# Dubai home prices in 19 currencies

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25669637.svg)](https://doi.org/10.5281/zenodo.25669637) &nbsp; **Q1 2020 – Q3 2026** · [Read the study on Taza](https://taza.ae/research/studies/dubai-home-prices-in-foreign-currencies/) · [Research library](https://taza.ae/research/studies/)

**[Try the interactive comparison](https://taza.ae/research/desk/dubai-home-prices-in-foreign-currencies/explore.html)** · [Hugging Face](https://huggingface.co/datasets/taza-ae/dubai-home-prices-in-foreign-currencies) · [Notebook](study.ipynb) · [Source CSV](data.csv) · [Method](METHOD.md) · [العربية](#بالعربية)

**Dubai’s residential price index barely moved in the year to the third quarter of 2026. In Indian rupees the same index rose 9.80%. In Australian dollars it fell 7.07%.**

Two households could have followed exactly the same property market and been more than 16 percentage points apart on what happened to the price in their savings currency. Neither needed to choose a different neighbourhood, negotiate a better deal or even visit a different property.

We combined the [Dubai Data and Statistics Establishment’s quarterly residential price index](https://github.com/taza-ae/dubai-official-indices/blob/b62835356dadf3fa8215a5c6a2e53d41ebbc6532/SOURCES.md) with 1,729 daily observations from the [European Central Bank](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/index.en.html). The study follows 27 quarters across 19 currencies, including the UAE dirham and US dollar as controls. All the other currencies use the same dates. For every pair of quarters we also tried two alternative exchange rate conventions.

There are two quite different questions a buyer can ask. How much foreign currency would it take to pay an unchanged asking price of AED 1 million? And how much would it take if the home price had moved with the Dubai market? The tables keep the two answers separate.

## Five currencies cross zero

In the third quarter of 2025 Dubai’s general index stood at 108.12. A year later it was 108.45, a 0.31% increase. On that small base a modest exchange rate movement could reverse the sign. In five of the 17 currencies outside the AED and USD pair, it did. Those were the Australian dollar, Brazilian real, Chinese yuan, Norwegian krone and South African rand.

![Annual Dubai price index changes across 19 currencies in the third quarter of 2026.](chart.svg)

India and Australia illustrate how the arithmetic works. During the third quarter of 2025, AED 1 million converted to an average of about INR 23.78 million. A year later the very same dirham price converted to INR 26.03 million. That is the exchange rate effect alone. Let the price follow the general Dubai index as well and the second figure becomes INR 26.11 million.

For someone converting Australian dollars, the starting amount was about AUD 416,316. Paying the original AED 1 million a year later took about AUD 385,724. Allow the small Dubai price increase and the new figure becomes AUD 386,901. The local price increase absorbed a little of the currency gain.

| Savings currency | Cost of a fixed AED amount | Cost following Dubai’s general index |
| --- | ---: | ---: |
| Indian rupee | +9.47% | +9.80% |
| Japanese yen | +7.99% | +8.32% |
| Euro | +1.53% | +1.84% |
| Pound sterling | +0.32% | +0.63% |
| US dollar | 0.00% | +0.31% |
| Chinese yuan | −5.81% | −5.52% |
| Australian dollar | −7.35% | −7.07% |

Both columns compare Q3 2025 with Q3 2026. The first column prices a constant dirham amount. The second lets it move with the published index. In a sale with a fixed contract amount, only the first column describes what happened to that amount before conversion costs.

## One market average hides two property markets

For buyers who know what they are looking for, there is a reason to open the segment tables. The Dubai flats index fell from 107.74 to 106.83, a decline of 0.84%. The villa index rose from 111.03 to 120.69, an increase of 8.70%.

The difference is large enough to change the answer even for two households paying in the same currency. For a buyer using euros, the local decline in flats became an increase of 0.67%. For a buyer paying in pounds, flats still fell by 0.53%. The respective increases for villas were 10.36% and 9.05%.

![Changes in Dubai flats and villas across six currencies.](types.svg)

In Australian dollars the distance between the two series is particularly clear. The flats index fell by 8.13%. The villa index still rose by 0.71%. A single converted headline for the city would have pointed in the wrong direction for villas. In Indian rupees the increase for flats was 8.55% and for villas 18.99%.

All three published series enter the study independently. There is no attempt to recover the weighting of flats and villas by fitting the general index. That prevents a change in composition from turning into a spurious claim about one segment.

## A conversion date can change the headline

Consider a Singapore dollar budget. The mean of the ECB publication days gives a 0.03% rise in the general index. The median exchange rate gives a 0.09% fall. The last publication day of each quarter gives a 0.68% fall. Those are close enough to zero that the choice of day does more work than the sign of the headline.

![Annual changes under average, median and end-of-quarter rates.](timing.svg)

In all five currencies in which the main calculation showed a price decline, both alternatives still showed a decline. The size changed. For Australia, using the last published rate cut the 7.07% decline to 4.83%. In rupees the 9.80% increase became 8.26%.

A quarterly average gives each publication day one vote. A median reduces the influence of unusually high or low observations. A last-day calculation resembles a quarterly statement. None reproduces the conversion date of a deposit followed by a series of construction payments. For that question a buyer needs the actual amount, date and conversion terms for each instalment.

## How often did the two prices move in opposite directions?

There are 23 year-on-year comparisons between Q1 2020 and Q3 2026. We asked how many times the sign of the converted change differed from the sign of the dirham change. Then we applied the stricter test of requiring a reversal under all three exchange rate conventions.

![Nine currencies compared by number of opposite changes over 23 annual windows.](directions.svg)

For the Polish zloty, the result fell from seven comparisons to four. For the Australian dollar, all four survived. For the pound, one of the two survived. The Indian rupee recorded a single reversal under either rule. The Japanese yen had none, even though currency movements magnified several price increases.

The [interval table](intervals.csv) includes the 351 possible starting and ending quarters for each currency and segment. Across those intervals the Swedish krona had 41 sign reversals on the general index using average rates. Of these, 25 survived both alternative conversions. The Hong Kong dollar had two, neither of which survived. The intervals share observations and vary in length. These counts describe history and should never be converted into future odds.

## What the dollar tells us about the calculation

The [Central Bank of the UAE](https://centralbank.ae/en/our-operations/monetary-policy-and-domestic-markets/domestic-market-operations/) publishes two rates for its US dollar operations. We use their midpoint of 3.6725 dirhams per dollar as a constant analytical assumption. At this rate AED 1 million converts to about USD 272,294 before costs.

That assumption creates a useful audit. A constant currency conversion changes the price level but leaves percentage changes untouched. Over every interval the percentage returns in dollars and dirhams must match. The build checks this for all three price series. It separately checks that the local price change, currency change and their interaction add back to the combined change within rounding tolerance.

The euro calculation supplies another check. When the ECB quotes the dollar per euro, one euro is the numerator of the euro conversion. A stronger euro buys more dollars and therefore more dirhams at a fixed peg. Inverting that relationship would give a plausible-looking table with the wrong economic interpretation.

## Questions from readers

**Does a decline in a buyer’s currency mean sellers lowered their asking prices?**

No. The local price series is an official index of market prices. A foreign-currency decline can occur while that index rises. Asking prices, negotiated discounts and individual homes are outside this study.

**Can I use this for the return on a rental investment?**

These are nominal purchase-price comparisons. They leave out rent, financing, service charges, purchase fees, sale costs, taxes and conversion spreads. A return calculation would use cash flows on their respective dates.

**Why are some major currencies missing?**

The basket was fixed for this comparison and requires continuous daily observations from one source. It is a set of currency examples, independent of the nationalities of buyers. A resident earning and saving in dirhams would normally start with the dirham column.

**Why stop in September when there are later exchange rates?**

The last price observation in the source table is Q3 2026. Appending newer exchange rates while holding an old housing index fixed would introduce a different question. The study keeps a common endpoint.

## بالعربية

ارتفع مؤشر أسعار العقارات السكنية في دبي بنسبة ٠٫٣١٪ بالدرهم بين الربع الثالث من ٢٠٢٥ والربع الثالث من ٢٠٢٦. وعند تحويل المؤشر نفسه بمتوسط أسعار الصرف اليومية، ارتفع بنسبة ٩٫٨٠٪ بالروبية الهندية وانخفض بنسبة ٧٫٠٧٪ بالدولار الأسترالي. بقي اتجاه التغير في الحالتين نفسه عند استخدام وسيط أسعار الصرف أو آخر سعر منشور في الربع. وتختلف النتيجة بحسب نوع المسكن. فبالدولار الأسترالي انخفض مؤشر الشقق وارتفع مؤشر الفلل قليلاً. تستبعد المقارنة تكاليف التحويل والتمويل والشراء.

## What is in this release

How much of the change came from the currency? [Open the tool](https://taza-ae-dubai-data-desk.static.hf.space/dubai-home-prices-in-foreign-currencies/explore.html) to change the inputs, download the selected rows or share the comparison. The [complete kit](https://taza-ae-dubai-data-desk.static.hf.space/dubai-home-prices-in-foreign-currencies/dubai-home-prices-in-foreign-currencies.zip) includes an offline copy in `explore.html`.

**Main table · 1,539 rows** · [CSV](data.csv) · [JSON](records.json) · [Parquet](data.parquet) · [Field definitions](DATA-DICTIONARY.md) · [Schema](datapackage.json)

- [directions.csv](directions.csv) · 57 rows
- [intervals.csv](intervals.csv) · 20,007 rows

### Reproduce the analysis

Run `python3 build.py --check` from the extracted folder. [METHOD.md](METHOD.md) describes the inputs, requirements and checks. The [notebook](study.ipynb) works with the local tables. Run `python3 notebook.py` for the same calculation in a terminal.

### Charts and syndication

[High-resolution PNG](chart.png) · Editable SVGs · [Chart](chart.svg) · [Directions](directions.svg) · [Timing](timing.svg) · [Types](types.svg)

[Download the story metadata](story.json) for the key result, scope, limitations and attribution. Use the following HTML to publish a chart with a credit and a link to the interactive version.

```html
<iframe title="Dubai home prices in 19 currencies" src="https://taza.ae/research/desk/dubai-home-prices-in-foreign-currencies/embed.html" width="100%" height="720" loading="lazy" referrerpolicy="no-referrer" style="border:0"></iframe>
<p>Source · <a href="https://taza.ae/research/studies/dubai-home-prices-in-foreign-currencies/">Taza Research (taza.ae)</a> · Dubai home prices in 19 currencies<br>Data from DDSE · ECB statistics · CBUAE.</p>
```

> [Taza Research (taza.ae)](https://taza.ae/research/studies/dubai-home-prices-in-foreign-currencies/), “Dubai home prices in 19 currencies” v1.0.0. Data from DDSE · ECB statistics · CBUAE. https://doi.org/10.5281/zenodo.25669637

[Data and artwork terms](NOTICE.md) · [Software licence](LICENSE) · [Citation](CITATION.cff) · [File checksums](SHA256SUMS)

### Related Taza studies

- [How many project units did Dubai finish per 1,000 residents added?](https://github.com/taza-ae/dubai-completions-and-population)
- [When does Dubai rent stop covering the mortgage?](https://github.com/taza-ae/dubai-rent-vs-mortgage)
- [Taza Data Desk · all studies and downloads](https://taza-ae-dubai-data-desk.static.hf.space/)
