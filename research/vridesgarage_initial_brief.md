# V Rides Garage — Initial Brief & Current-State Triage

**Subject:** V-Rides Customs and Exotics LLC ("V Rides Garage"), Miami FL — classic-car / restomod dealer-builder
**Purpose:** Triage the current state ahead of the discovery call — enumerate the problems, their business
impact, and the evidence that qualifies each.
**Prepared:** 17 June 2026 · RealTimeData.ai

**Evidence base (every issue below is qualified against these, not assumed):**
1. **Client discovery responses** (text-message Q&A, 17 Jun 2026) — the owner's own words.
2. **Site-walkthrough video** (2 clips, 17 Jun 2026) — transcript + extracted frames.
3. **Open-source research** (see companion BI Dossier, Rev. 2) for business/market context.

Items grounded directly in the above are marked **[evidenced]**; reasonable inferences awaiting
confirmation are marked **[to confirm]** — none are presented as fact.

---

## 1. Current-state snapshot

V Rides has **strong, proven demand** and a **real production facility**, but is **constrained in the
middle** — converting bought cars into finished, sold cars. Sourcing works and selling works; the
binding constraint is **build/refurbishment throughput.** Compounding it, operations appear to run on
**manual/tribal tracking with incomplete per-car data**, so the constraint is neither *measured* nor
*managed*, and the data needed to optimise buying, building, and pricing is not being captured.

> **Owner, on the floor (transcript):** *"This kind of becomes our main work area where we're really
> pushing the cars out … a lot of that back house stuff is kind of storage of cars that we're going to
> get to."* — i.e., a backlog of bought-but-unstarted cars, in their own words.

**Net:** this is an **execution problem, not a market problem** — which is the most fixable, highest-ROI
class of problem a business can have.

---

## 2. Triage summary

| # | Problem | Severity | Qualified by | Business impact (headline) |
|---|---|---|---|---|
| P1 | Build/refurbishment **throughput bottleneck** | **Critical** | Q4 + transcript + Figs 3–4 | Caps cars sold/yr → **direct revenue ceiling** |
| P2 | **Capital frozen** in backlog / idle inventory | **High** | Transcript + Figs 2,4 | ~$1M–$2.5M (est.) in non-earning assets; cash drag |
| P3 | **No production-control / status visibility** (manual) | **High** | Footage + Q2 + [to confirm] | Delays invisible until too late; coordination/search tax |
| P4 | **Incomplete per-car cost/economics data** | **High** | Q2 | Can't compute true profit/car; decisions made blind |
| P5 | **No pricing / trend intelligence** | **High** | Q5 | Margin left on table; success metric unmeasurable today |
| P6 | **Website is a brochure**, not lead-capture/ops asset | Medium | Q1 | Under-monetised funnel; manual leads; missed referrals |
| P7 | **Marketing is ad hoc / early-stage** | Medium | Q6 | Growth tied to founder effort; reach left unexploited |
| P8 | **Physical space / capacity** constraint | Medium (compounding) | Figs 2,4 | Hard limit on concurrent builds; compounds P1 |

---

## 3. Problem register (detail)

### P1 — Build/refurbishment throughput bottleneck · **Critical** · [evidenced]
**Issue.** The shop cannot finish cars fast enough to match its ability to buy and sell them.
**Qualified by:**
- *Q4 (what doesn't work):* "**Getting cars done fast** … turnaround time is limiting how many cars can
  move through the pipeline, which **directly caps revenue.**"
- *Q3 (what works):* "**Selling is easy**" — so throughput, not demand, is the limiting factor.
- *Transcript:* "back house … storage of cars that we're going to **get to**."
- *Photographic evidence:* see Figs 3–4 below — multiple cars simultaneously torn down, dense WIP.

**Business impact.** In a business where the sale is effectively guaranteed, **every car-week of delay
is deferred (or lost) revenue.** Throughput is the literal ceiling on annual sales; raising it is the
single highest-leverage move available.
**Likely specific constraint (from full-footage review):** a **single shared paint booth** that every
repaint must pass through, plus shared lifts and limited floor space — classic single-resource
bottlenecks where cars queue and stall. Worth confirming as the first thing to instrument.

<figure>
<img src="file:///mnt/projects/dev/vridesgarage/discovery/frames1/f_013.jpg"/>
<figcaption><strong>Fig. 3 — Multiple cars mid-build at once.</strong> Several vehicles in
simultaneous teardown/assembly (engine bays open), heavy parts shelving — high work-in-progress
competing for the same labour, bays, and parts. Evidence for P1, P3, P4.</figcaption>
</figure>

<figure>
<img src="file:///mnt/projects/dev/vridesgarage/discovery/frames1/f_020.jpg"/>
<figcaption><strong>Fig. 4 — WIP density &amp; vertical stacking.</strong> Cars packed across the floor
and stacked on lifts; a curtained paint/body zone at left. The physical signature of a
throughput- and space-constrained pipeline. Evidence for P1, P2, P8.</figcaption>
</figure>

### P2 — Capital frozen in backlog / idle inventory · **High** · [evidenced]
**Issue.** A "back house" of bought-but-unstarted cars sits as non-earning inventory.
**Qualified by:** transcript ("cars we're going to get to"); footage shows covered/stored and
stacked vehicles (Figs 2, 4); BI Dossier estimates **15–25+ vehicles on site (~$1M–$2.5M float, est.).**
**Business impact.** Cash locked in assets that aren't selling → holding/financing cost, opportunity
cost, and reduced ability to fund faster builds or new acquisitions. The backlog is both a *symptom* of
P1 and a *drag* that worsens it.

<figure>
<img src="file:///mnt/projects/dev/vridesgarage/discovery/frames1/f_001.jpg"/>
<figcaption><strong>Fig. 2 — Mixed finished / in-build / stored inventory.</strong> A covered car in
the foreground, a convertible with its front end apart, and a vehicle racked at right — capital sitting
in vehicles at every stage. Evidence for P2.</figcaption>
</figure>

### P3 — No production-control / status visibility · **High** · [evidenced + to confirm]
**Issue.** No system is visible for tracking where each car is, what it's waiting on, or which jobs are
behind. Status appears to live on paper / in people's heads. *(Manual basis is [to confirm] — office not
filmed — but across **all 30 extracted frames**, no job board, status screen, or workstation appears
anywhere on the floor.)*
**Qualified by:** absence of any tracking system across all frames; *Q2* implies the existing inventory
system lacks operational fields.
**Business impact.** You can't manage what you can't see: delays surface too late, no one can answer
"which car is behind and why," and staff spend time **chasing and searching** for status rather than
building. *(Knowledge-worker studies put information-search at ~20–30% of working time — directional,
to be validated for this shop, not asserted.)*

### P4 — Incomplete per-car cost/economics data · **High** · [evidenced]
**Issue.** The inventory record doesn't capture the fields needed to know what each car actually costs
or earns.
**Qualified by:** *Q2:* the system "needs … **make, model, year, purchase price, work done, time in
shop, and final sale price.**"
**Business impact.** Without purchase price + work cost + time + sale price per car, **true profit per
car is unknown**, so sourcing and pricing are guesses. This is the foundational data gap beneath P5.

### P5 — No pricing / trend intelligence · **High** · [evidenced]
**Issue.** No way to learn why comparable cars sell for more or less, or which cars/price-points perform.
**Qualified by:** *Q5 (measure of success):* "**Seeing trends — why the same cars sell for more or
less**" (condition, mileage, timing, listing copy, seasonality — none logged today).
**Business impact.** Margin is left on the table on **both buy and sell sides**, and the owner's *own
definition of success* is currently unmeasurable. A feedback loop here is a direct pricing/sourcing edge.

### P6 — Website is a brochure, not a lead-capture / operational asset · **Medium** · [evidenced]
**Issue.** The site exists but functions as a static brochure rather than a working funnel.
**Qualified by:** *Q1:* it "should be functioning as a **lead capture tool, not just a brochure** —
inventory listings, contact forms … referrals or … track their car's status."
**Business impact.** Top-of-funnel is under-monetised; leads are handled manually; referrals and
customer self-serve (e.g., build-status) are missed. *(Note: site is currently Cloudflare-gated to
outside tools — see Dossier.)*

### P7 — Marketing is ad hoc / early-stage · **Medium** · [evidenced]
**Issue.** Marketing relies on founder effort and untested ideas, not a repeatable engine.
**Qualified by:** *Q6:* "**Still early**" — ideas on the table (giveaway car, TikTok/Reels build
transformations, a partner/referral-tracking agent) are not yet systems.
**Business impact.** Growth is capped by founder time; the highest-organic-reach lever for this niche
(transformation content) and a referral flywheel are recognised but unexploited.

### P8 — Physical space / capacity constraint · **Medium (compounding)** · [evidenced]
**Issue.** The facility is at or near physical capacity.
**Qualified by:** footage — cars stacked vertically on lifts, bays packed bumper-to-bumper (Figs 2, 4).
**Business impact.** A hard ceiling on how many cars can be in build at once, which **compounds P1** and
limits the upside of any throughput gains until space or flow is addressed.

---

## 4. Strengths to protect (don't "fix" what works)

- **Demand / sales** — "selling is easy"; product-market fit is established (*Q3*). The constraint is
  downstream of demand, so improvements convert directly to revenue.
- **Brand & audience** — ~23K Instagram following and a facility purpose-built as a content set.
- **Full in-house capability** — mechanical + body/paint + parts under one roof (footage).

---

## 5. What this brief establishes

The current state is a **classic execution-constraint pattern**: demand solved, money made on buying and
selling, but the **middle (build throughput) is the bottleneck — and it is invisible because the data and
controls to manage it don't exist.** P3–P5 (no visibility, no per-car economics, no trend intelligence)
are why P1–P2 (throughput, frozen capital) persist and can't be quantified internally.

**Recommended next step (discovery call):** confirm the [to-confirm] items and **quantify** the
constraint — in particular the root cause of P1: is a stalled car usually waiting on **a free bay, free
hands, a part, or money?** Those four lead to different fixes. Baseline the core metrics (avg days-in-shop,
cars/yr, backlog count, avg buy/sell) so improvement can be measured against a real starting point.

---

*Prepared by RealTimeData.ai · travisedwarddayton@gmail.com · 17 June 2026. An initial current-state
triage based on client discovery responses, site footage, and open-source research; estimates are
labelled and to be confirmed with the company.*
