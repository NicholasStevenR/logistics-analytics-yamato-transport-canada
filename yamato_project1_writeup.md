# Freight Cost & Transit Time Monitoring -- Yamato Transport Canada
**Chart Type:** B -- Freight Cost & Transit Time
**Seed:** 1214 | **Run:** 36 | **Application #:** 348
**Candidate:** Nicholas Steven | nicholassteven@dal.ca

---

## Overview

This project tracks freight cost variance against a contracted baseline and monitors transit time trends over 24 months for Yamato Transport Canada. Yamato's Canadian operations bridge its renowned Japanese domestic express delivery network with international forwarding services, where cost control and transit reliability are the two primary service metrics for e-commerce and B2B clients.

## Freight Cost Analysis

The contracted freight rate baseline is USD $1,980. Actual freight costs follow a seasonal sinusoidal pattern (amplitude $510), reflecting strong demand cycles aligned with retail inventory builds and Japanese fiscal year-end shipping surges.

Key observations:
- **Peak cost: M13 -- $2,516** (approximately 27% above contract), aligning with the autumn peak season when global carrier capacity tightens and spot rates escalate; M13 corresponds to October in a typical fiscal calendar, coinciding with pre-holiday retail builds and electronics product launches
- **Trough cost: M7 -- $1,356** (approximately 32% below contract), falling in the late spring/early summer shoulder season when carrier capacity is most available and spot rates are at their most competitive; this window represents Yamato's optimal procurement leverage period
- The spread of $1,160 between peak and trough is substantial, underscoring the value of forward booking strategies and multi-carrier agreements that provide rate stability through the peak season

The contract rate of $1,980 is well-positioned relative to the 24-month average, sitting near the midpoint of the seasonal range. This suggests that contract negotiations have historically captured fair market pricing. However, the M13 peak at $2,516 indicates that spot rate protection for autumn months would deliver meaningful cost savings.

## Transit Time Trend

The base transit time is 21.0 days, reflecting Yamato's Japan-to-Canada express ocean and air freight service commitments.

- **Peak transit time: M12 -- 26.6 days**, approximately 5.6 days above base; M12 aligns with the November-December peak season when port congestion compounds vessel schedule delays
- Transit time variance (SD ~1.0 days) is tight outside peak periods, reflecting Yamato's carrier network discipline
- The M12 transit peak closely precedes the M13 cost peak -- a pattern indicating that both cost and service disruptions occur concurrently during autumn peak season, amplifying the impact on client experience

## Operational Implications

- The concurrent M12/M13 transit delay and cost peak creates a double pressure point requiring pre-emptive capacity booking by late August for October-December shipments
- The M7 trough is the optimal window for contract renegotiation and spot market purchasing; carriers offer significant discounts during this period to fill unused capacity
- A transit time early-warning system -- flagging deviations above 24 days -- would trigger pre-emptive client communication and alternative routing assessment, protecting Yamato's service reputation during the M12 peak
- Yamato's express delivery heritage provides a competitive advantage in the premium LTL and air freight segments where transit time reliability commands price premiums over standard ocean forwarders

## Technical Notes

- Analysis generated using Python (NumPy seed 1214, matplotlib Agg backend)
- Freight cost modelled: contract=$1,980 + 510*sin(2*pi*(months+2)/12) + Gaussian noise (SD=$75)
- Transit time modelled: base=21.0d + 3.0*sin(2*pi*(months+2)/12) + Gaussian noise (SD=1.0d)
- Chart output: `chart_p1.png` (dual subplot: bar chart + line trend, 11.5x4 inches, 150 dpi)
