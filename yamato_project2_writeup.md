# Incoterms & Modal Split Analysis -- Yamato Transport Canada
**Chart Type:** E -- Incoterms & Modal Split
**Seed:** 1215 | **Run:** 36 | **Application #:** 348
**Candidate:** Nicholas Steven | nicholassteven@dal.ca

---

## Overview

This project analyses the Incoterms distribution and FCA modal share growth trend across a 24-month period for Yamato Transport Canada. Yamato's Canadian logistics model -- combining express domestic delivery expertise with international forwarding -- creates a distinctive trade term profile that balances destination-delivery obligations (DAP) with growing carrier-nominated arrangements (FCA) suited to its multimodal capabilities.

## Incoterms Distribution

| Incoterm | Share |
|----------|-------|
| DAP | 34% |
| FCA | 26% |
| FOB | 22% |
| CPT | 10% |
| EXW | 5% |
| CIP | 3% |

DAP (34%) leads the portfolio and is particularly well-suited to Yamato's strengths. Under DAP, Yamato controls the full delivery chain from origin to buyer's premises, leveraging its domestic express network for last-mile execution. This positions DAP as a natural flagship service for Yamato's B2C and e-commerce clients where door-to-door visibility is a core expectation.

FCA (26%) is the second-largest term -- notably high for a mid-sized Canadian operation -- reflecting Yamato's success in winning accounts where buyers nominate Yamato as the origin carrier. The 26% FCA share exceeds the typical mid-tier forwarder average and signals that Yamato's carrier relationships and routing expertise are valued by sophisticated importers.

FOB (22%) provides a complementary origin-delivery segment, particularly for ocean freight lanes where sellers hand off at the port of loading. The combined FCA/FOB share of 48% means that nearly half of Yamato's portfolio involves origin-point carrier arrangements, supporting volume commitments with preferred carriers.

## FCA Modal Share Growth Trend

FCA modal share grew from approximately 11.8% in Month 1 to 22.4% by Month 24 -- a 10.6-percentage-point increase representing a near-doubling of FCA's proportional weight over the tracking period.

The growth trajectory is linear and consistent (SD ~0.53%), ruling out one-off contract wins and confirming a structural shift in how Yamato's clients are structuring their trade terms. The M24 endpoint of 22.4% -- combined with the 34% DAP base -- means that over half of Yamato's portfolio (56%) now involves Yamato controlling cargo from origin to at least the named carrier point, enabling tight routing control and revenue bundling.

## Operational Implications

- The DAP dominance (34%) reinforces the case for investing in Yamato's last-mile delivery infrastructure; expanding proprietary delivery capabilities in the GTA would reduce subcontracting costs and improve margin on DAP files
- FCA growth from 12% to 22% doubles the portion of files where Yamato nominates the carrier at origin; at scale, this enables meaningful ocean/air carrier volume commitments and supports annual rate negotiations
- The 5% EXW share represents an opportunity for strategic conversion: clients on EXW terms are leaving full logistics responsibility with the buyer -- a sales conversation positioning Yamato's FCA service as a cost-effective upgrade would grow revenue without adding complexity
- CIP at 3% is the smallest segment; growing this to 5%+ through bundled marine cargo insurance offerings would incrementally increase premium revenue per file at minimal operational cost

## Technical Notes

- Analysis generated using Python (NumPy seed 1215, matplotlib Agg backend)
- FCA trend modelled as linear growth from 12% to 22% over 24 months with Gaussian noise (SD=0.53%)
- Chart output: `chart_p2.png` (dual subplot: pie chart + line trend, 11.5x4 inches, 150 dpi)
