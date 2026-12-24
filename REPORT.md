# Second Shift — River Steps at Atal Bridge Landing, Ahmedabad

**Case Code-X 2026 · Full analysis and launch recommendation**

**Recommendation:** Launch **River Steps**, the evening-outing café, on the **west-bank lower promenade at the Atal Bridge landing, Navrangpura / Sabarmati Riverfront West, Ahmedabad** (≈ **23.0164°N, 72.5756°E**). Run **Thursday–Saturday, 6–10 pm, 7 January–27 March 2027** (12 weeks, 36 evenings). Launch with a **new events partner, SAAG (South Asian Association for Gastronomy)**, under the River Steps partner terms. Projected 12-week surplus: **₹28,883**. If Music-driven partner demand does not repeat, the plan still makes **₹24,951**. The direct-only fallback, replacing 50% of former partner units, projects **−₹12,460**. Switch from partner-led to own-plan from **Week 5 (4 February 2027)** if cumulative partner units by the end of **Week 4 (30 January 2027) are 79 or fewer**.

*All monetary values are in Indian rupees (INR). Launch volumes are run-rate estimates built from the pilot and are labelled as such. Local facts were retrieved on 24 December 2026 unless stated otherwise.*

---

## 1. Executive summary

| Decision | Recommendation |
|---|---|
| Café format | **River Steps** — highest pilot surplus, highest contribution, no single-buyer dependence, robust to event and week exclusion |
| City / neighbourhood / spot | **Ahmedabad / Navrangpura, Sabarmati Riverfront West / lower promenade at the Atal Bridge landing** |
| Window | **Thu 7 Jan–Sat 27 Mar 2027**, 36 evenings, 6–10 pm |
| Local finding | Ahmedabad Jan–Mar is the **dry season**; the three pilot Rain Saturdays become ordinary Saturdays — **+₹11,230** to 12-week contribution |
| Launch model | **Partner plan with SAAG**; new partner, orders estimated at the dry-season pilot run-rate, not guaranteed |
| Partner plan surplus | **₹28,883** base; **₹24,951** if no Music/event uplift repeats |
| Own plan surplus | **−₹12,460** at 50% replacement of former partner units; **+₹16,714** at 100% replacement; break-even at **413.6 replacement units (71.4%)** |
| Switch rule | At the **Week-4 checkpoint (30 Jan 2027)**, if cumulative SAAG partner units are **≤79**, switch from **Week 5 (4 Feb 2027)** to the own plan |
| Fixed spending | **₹148,400** in both plans, within the **₹1,50,000** cap |

The pilot says River Steps is the best of three good formats, but only narrowly better than Office Court (₹22,693 vs ₹20,950). The difference is not the headline surplus alone: Office Court's partner revenue leans on one large buyer (Partner_A accounts for 450 of 825 partner units, 54.5%). River Steps' direct channel is 61.2% of contribution, and the format still wins when event evenings are normalised (₹29,991 vs ₹18,755) and in 8 of 12 leave-one-week-out tests.

The local research does two jobs. First, it grounds the choice of Ahmedabad and the Atal Bridge landing in current footfall, night-time use, and the 2027 Flower Show. Second, it changes the numbers: Ahmedabad's January–March is dry, so the three rain-hit Saturdays in the pilot are not a fair base for a winter launch. That one local finding adds **₹11,230** to the 12-week contribution.

At the spot, the partner plan is the better plan if SAAG delivers. It is not a bet on guaranteed partner sales: the base volume is the pilot's dry-season run-rate, and the fallback is pre-decided. The switch rule makes the downside explicit and time-bound.

---

## 2. Pilot P&L: River Steps wins, but not by much

The pilot uses 36 evenings per format, the stated venue and partner fees, ₹50,400 of operations, and each site's actual marketing spend. Direct contribution is sales less base product cost. Partner contribution is partner revenue less product cost, partner-specific discounts/handling, and (for River Steps) ₹17 per premium portion prepared. Premium preparation applies only to River Steps partner sales of Cold_coffee and Brownie_set.

| 12-week pilot | Reading Room | Office Court | **River Steps** |
|---|---:|---:|---:|
| Direct units | 1,229 | 1,209 | 1,247 |
| Partner units | 1,285 | 825 | 539 |
| **Total units** | 2,514 | 2,034 | **1,786** |
| Direct contribution | ₹85,658 | ₹95,715 | **₹101,607** |
| Partner contribution, gross | ₹67,742 | ₹64,975 | ₹78,505 |
| Premium preparation cost | — | — | ₹14,059 |
| **Partner net contribution** | ₹67,742 | ₹64,975 | **₹64,446** |
| **Total contribution** | ₹153,400 | ₹160,690 | **₹166,053** |
| Channel mix (direct / partner net) | 55.8% / 44.2% | 59.6% / 40.4% | **61.2% / 38.8%** |
| Venue fee | ₹60,000 | ₹65,000 | ₹74,000 |
| Partner fee | ₹16,000 | ₹20,000 | ₹12,000 |
| Operations | ₹50,400 | ₹50,400 | ₹50,400 |
| Marketing (actual) | ₹6,340 | ₹4,340 | ₹6,960 |
| **Fixed costs** | ₹1,32,740 | ₹1,39,740 | **₹1,43,360** |
| **12-week surplus** | ₹20,660 | ₹20,950 | **₹22,693** |

Source: `CODEX2026/Pilot.csv` and `CODEX2026/Menu.csv`; calculations in `analysis/step1_pilot_pnl.py`.

### Why River Steps over Office Court, the closest rival

Office Court is only **₹1,743** behind. The case for River Steps rests on four differences:

1. **Higher contribution, not just higher revenue.** River Steps generates ₹166,053 of contribution after all partner terms and premium preparation, ₹5,363 more than Office Court. Its fixed costs are ₹3,620 higher, leaving ₹1,743 more surplus.
2. **No equivalent single-buyer concentration.** Office Court's Partner_A supplies **450 of 825 partner units (54.5%)**. If that account is cut by 25%, Office Court's surplus falls to **₹12,090**; by 50% to **₹3,230**; by 100% to **−₹14,491**. River Steps has no Partner_A-type line and its direct channel is the larger share of contribution.
3. **More robust to special events and to any one week.** Replacing each event evening with the same-weekday, non-event average gives Reading Room ₹14,737, Office Court ₹18,755 and River Steps **₹29,991**. In leave-one-week-out tests, River Steps wins **8 of 12** weeks; Office Court wins Weeks 4–5 and Reading Room wins Weeks 8–9.
4. **Better fit with a public evening-outing venue.** River Steps sells to people already out for the evening. Its pilot demand peaks on Saturday (mean 62.2 units versus 37.3 on Thursday), and its best evenings are event evenings. That is a format that can travel to a landmark riverfront landing.

### What the pilot also says about risk

| River Steps diagnostic | Pilot observation | Launch implication |
|---|---|---|
| Direct conversion | 1,039 direct bills / 6,998 passers = **14.9%** | Direct demand is selective; the cart cannot rely on passers alone |
| Order size | 1.20 direct units/bill; 1.46 partner units/bill | Partner bills are larger; losing partner volume hurts |
| Peak demand | 85 units on the best evening; 110-unit cap | Headroom exists; base launch is 52 units/evening |
| Wait time | Mean 4.73 min; max 7.0 min | Service is not the binding constraint at pilot volumes |
| Direct repeat | 79 / 1,039 bills = **7.6%** | Outing traffic is transient; build a direct list and deliberate repeat mechanics |
| Partner repeat | 36 / 370 bills = 9.7% | Partner demand is event-led, not habit-led |
| Premium preparation | 827 portions prepared, 539 sold, 288 left over = **₹4,896 waste** | Do not over-prepare premium batches; pre-orders and batching are an upside lever |
| Marketing | ₹6,960 total, ₹193/evening; correlation with units ≈ 0.03 | More spend alone will not buy footfall; targeting matters |
| Channel stress | Direct-only surplus −₹41,753; partner-only −₹78,914 | Both channels are needed; the launch must keep direct and partner working together |

The low direct repeat rate is the most important weakness. It does not overturn the format choice, but it shapes the launch plan: the first purchase is a low-friction trial, and the repeat mechanism has to be built from scratch.

---

## 3. City, neighbourhood and exact spot

### Choice

- **City:** Ahmedabad, Gujarat.
- **Neighbourhood:** Navrangpura / Sabarmati Riverfront West.
- **Exact spot:** the **west-bank lower promenade at the Atal Bridge landing**, in the 940 m stretch between Sardar Patel Bridge and Atal Bridge. This is **Section A** of SRFDCL's lower-promenade EOI: the linear promenade along the retaining wall from the Atal Bridge landing/MyBYK stand to the cruise jetty, approximately **23.0164°N, 72.5756°E**.
- **Service window:** Thursday–Saturday, **6–10 pm**; calendar **7 January–27 March 2027** (36 evenings).

### Why this spot fits River Steps

**1. The footfall is real and recurring.** SRFDCL data reported by *The Hindu* show the Atal Bridge drew **more than 77.71 lakh visitors** and **₹27.70 crore** in revenue since its August 2022 opening; between April and October 2025 alone it received **8.51 lakh visitors** and collected **₹4.82 crore**. *The Indian Express* reports 77,71,269 visitors from 31 August 2022 to October 2025 and revenue at about 37% of the bridge's ₹74 crore project cost. These are citywide attraction numbers, not a forecast for a single cart, but they establish the landing as a habitual evening destination rather than a speculative one.

**2. The evening is the use case.** The bridge is an outing attraction, and the pilot's River Steps format is built for people already on an evening outing. SRFDCL extended Atal Bridge, Flower Park and Moon Trail Park access during the summer vacation effective 25 May 2026: gardens are open till 11 pm, ticket booking until 11 pm, and visitors can stay until midnight. The launch assumes only 6–10 pm, so it does not depend on the extension surviving outside summer.

**3. The calendar adds demand without relying on it.** The 2027 International Flower Show runs at the Sabarmati Riverfront from **1–18 January 2027**, with an estimated ₹25 crore budget, about 60 flower sculptures and 10 food stalls; entry is ₹100 on weekdays and ₹120 on weekends, and Atal Bridge access is bundled with the ticket. **Two of the 12 launch weeks overlap the show.** The base forecast does not add a Flower Show uplift; the show is used only for launch timing and the two-week marketing burst.

**4. The promenade is being programmed for exactly this daypart.** In November 2026 SRFDCL invited an EOI to appoint a master agency for the 940 m west-bank stretch. The EOI divides it into Section A (515 m × 9 m along the retaining wall), Section B (295 m × 40 m plaza) and Section C (130 m × 30 m under-bridge area). Proposed programming includes projection mapping on the Section A wall from **7:30–11:30 pm**, 3D holograms, City Games Night on at least three evenings a week, and weekend music/garba. The final EOI receipt date was 30 November 2026, so this is a **pipeline signal, not an operating calendar**. It supports the spot choice; no EOI-driven footfall is assumed in the P&L.

**5. The site is weather-compatible with the launch window.** Ahmedabad's January–March is the dry season. JMA climate normals for station 42647 show average January, February and March precipitation of **1.1 mm, 0.9 mm and 1.0 mm**, against July's 321.3 mm and August's 236.9 mm. That is the basis for the local finding in Section 5.

**Demand sanity check:** base launch volume is the dry-season pilot run-rate, **~52 units per evening** (1,302 direct units + 580 partner units over 36 evenings). The pilot's best evening was 85 units and the cap is 110. The plan therefore does not need the Atal Bridge crowd to behave better than the pilot crowd; it needs the pilot rate to hold. Even a 29% increase on the pilot peak would hit the cap on one evening, so peak-night pre-order batching and a 110-unit ceiling are operationally required.

---

## 4. Competition and positioning

Prices below are menu prices observed through Swiggy's public restaurant catalogue from the launch coordinates on **24 December 2026**; links were opened on the same date. Media and Swiggy prices are listed menu prices, before any platform offer or delivery fee.

| Outlet (nearest organised cafés) | Distance from spot | Item observed | Menu price | Source |
|---|---:|---|---:|---|
| **Wagh Bakri Tea Lounge**, Navrangpura | 2.1 km | **Cold coffee / Frappe (350 ml)** | **₹285** | [Swiggy outlet page](https://www.swiggy.com/restaurants/wagh-bakri-tea-lounge-navrangpura-navrangpura-2-274015) |
| Wagh Bakri Tea Lounge | 2.1 km | Filter Coffee | ₹199 | Same |
| Wagh Bakri Tea Lounge | 2.1 km | Classic walnut brownie | ₹184 | Same |
| Wagh Bakri Tea Lounge | 2.1 km | Maska Bun / Poha | ₹129 / ₹145 | Same |
| **Udupi Shree Darshini Restaurant**, Ellis Bridge | 0.9 km | **Cold Coffee** | **₹160** | [Swiggy outlet page](https://www.swiggy.com/restaurants/udupi-shree-darshini-restaurant-ellis-bridge-navrangpura-63469) |
| Udupi Shree Darshini Restaurant | 0.9 km | Coffee (filter) | ₹70 | Same |
| **Starbucks Coffee**, Ellis Bridge | 2.8 km | **Cold coffee** | **₹330** | [Swiggy outlet page](https://www.swiggy.com/restaurants/starbucks-coffee-ellisbridge-navrangpura-762592) |
| Starbucks Coffee | 2.8 km | Filter Coffee | ₹295 | Same |

*Distances are Swiggy last-mile travel distances from 23.0164, 72.5756. The primary comparison is Wagh Bakri Tea Lounge: a known Ahmedabad café brand, 2.1 km away, with a 350 ml cold coffee/frappe at ₹285.*

| Our direct offer | Our price | Nearest benchmark | Price gap | Why a customer chooses us |
|---|---:|---|---:|---|
| **Cold Coffee** | **₹139** | Wagh Bakri cold coffee/frappe ₹285 | **51.2% lower** | Same cold-coffee need at a riverfront impulse price; ₹146 saved |
| **Brownie Set** (brownie + cold coffee) | **₹209** | Wagh Bakri cold coffee alone ₹285; brownie alone ₹184 | ₹25 above cold coffee alone; only ₹25 above brownie alone | Two-item hero bundle at a price below one competitor coffee; sharing/outing purchase |
| Filter Coffee | ₹89 | Udupi ₹70; Wagh Bakri ₹199 | ₹19 above Udupi, 55% below Wagh Bakri | Not the cheapest filter coffee; convenience and riverfront location justify the local premium, but we do not lead with it |
| Chai / Lime Soda | ₹59 / ₹79 | Local tea/soda alternatives | Value position | Low-ticket add-ons for mixed groups |
| Poha / Bun Maska / Sandwich sets | ₹149 / ₹109 / ₹189 | Wagh Bakri Poha ₹145, Maska Bun ₹129 | Mixed | Food attach to increase units per bill without making coffee expensive |

**Positioning:** the cart is not trying to be a cheaper version of every café. It is a **riverfront hero bundle**:

- Cold Coffee at **₹139** versus Wagh Bakri's **₹285** and Starbucks' **₹330**; and
- Brownie Set at **₹209**, a brownie plus a cold coffee for only ₹25 more than Wagh Bakri's cold coffee alone.

Wagh Bakri's classic walnut brownie at ₹184 is the anchor that makes the bundle legible: for ₹25 more, the customer gets the brownie *and* a cold coffee. The 2.1 km distance and the two-item bundle separate us from a straight café price comparison. The filter coffee is deliberately not the headline; it is priced at ₹89 against Udupi's ₹70 to protect margin, while the bundle does the acquisition work.

---

## 5. Local finding: the dry season changes the pilot baseline

### Finding

The pilot records **three Rain Saturdays** for River Steps (Weeks 2, 6 and 10), with 103 units and ₹8,506 of contribution across them. Ahmedabad's January–March, by contrast, sits in the dry season: JMA monthly normals show **1.1 mm, 0.9 mm and 1.0 mm** of precipitation for January, February and March. The pilot's rain assumption does not belong in a January–March launch.

**Change to the pilot assumption:** replace the three Rain Saturdays with the average of the seven non-event (ordinary) Saturdays, which is the pilot's normal Saturday behaviour.

### Calculation

| Step | Value |
|---|---:|
| Three Rain Saturdays: actual contribution | ₹8,506.00 |
| Seven non-event Saturdays: mean contribution | ₹6,578.71 |
| Three ordinary Saturdays at that mean | 3 × ₹6,578.71 = ₹19,736.14 |
| **Impact on 12-week contribution** | **₹19,736.14 − ₹8,506.00 = +₹11,230.14** |
| Direct component | +₹5,159.43 |
| Partner-net component | +₹6,070.71 |
| Pilot surplus after rain normalisation (pilot fixed costs) | ₹22,693 + ₹11,230.14 = **₹33,923.14** |
| If the two Music Saturdays are also normalised away (pilot surplus) | **₹29,990.57** |

The dry-season adjusted pilot contribution is **₹177,283.14**. The launch base uses that run-rate, not the raw pilot. Because Music events added contribution in the pilot (their removal costs −₹3,932.57 after rain normalisation), the partner plan also reports a **no-Music downside of ₹24,950.57**. That is the conservative number to keep in view; the headline partner plan keeps the pilot's event-led Saturday behaviour because the partner proposition is precisely to recreate that behaviour.

---

## 6. Launch plan: partner versus own

### Shared base

Launch volumes are the **dry-season-normalised River Steps run-rate** for 36 evenings:

- Direct: 1,306.9 units; contribution **₹106,766.43**.
- Partner: 579.7 units; net contribution **₹70,516.71**; average **₹121.64 per partner unit**.
- Total contribution: **₹177,283.14**; average **52.4 units/evening** versus a 110-unit cap.

Both plans keep the River Steps venue fee (₹74,000) and operations (₹50,400). The fixed-cost budget is **₹1,48,400** in both cases, below the ₹1,50,000 cap.

### Partner plan — recommended

Partner: **SAAG (South Asian Association for Gastronomy)**. SAAG is a plausible local partner because it co-organised the **Food For Thought Fest** with Ahmedabad Municipal Corporation at the Sabarmati Riverfront Event Centre (13–16 November 2025), including a **Coffee Pavilion** with live roasting, brewing and workshops ([The Indian Express](https://indianexpress.com/article/cities/ahmedabad/food-for-thought-fest-international-food-fest-from-november-13-16-10348146/), 5 Nov 2025). SAAG already works at the riverfront, has coffee-programming credibility, and can extend its pavilion into a low-risk recurring Thursday–Saturday offer during the winter season. **The partnership is proposed, not signed; no SAAG Jan–Mar 2027 schedule was found, and no sales are guaranteed.**

- **Why SAAG participates:** incremental coffee audience at the riverfront during the Flower Show and dry-season window; no guaranteed minimum inventory; its members get a local evening offer; it can test a recurring coffee format without owning a cart.
- **Estimated orders:** the pilot's partner run-rate is **539 units** (actual) or **579.7 units** after dry-season normalisation — **48.3 partner units/week, 16.1/evening**, about **398 partner bills** at the pilot's 1.457 units/bill. This is an **estimate**, not a commitment.
- **Terms:** River Steps partner terms apply; partner sells only **Cold_coffee** (partner price ₹184) and **Brownie_set** (₹254); buyer pays the ₹45 premium; ₹17 is incurred per premium portion prepared.
- **Fixed costs:** ₹74,000 venue + ₹12,000 partner fee + ₹50,400 operations + ₹12,000 marketing = **₹1,48,400**.
- **Projected surplus:** ₹177,283.14 − ₹148,400 = **₹28,883.14**.
- **No-Music downside:** ₹173,350.57 − ₹148,400 = **₹24,950.57**.
- **Break-even partner volume:** **342.3 units** (28.5/week; 9.5/evening), or 115 units by the end of Week 4.

### Own plan — fallback

Drop the partner fee and all partner terms; start direct with no customer list. All former partner units disappear unless direct acquisition replaces them. The own plan spends **₹24,000 on marketing** instead of ₹12,000, so fixed costs are still **₹1,48,400** (₹74,000 venue + ₹50,400 operations + ₹24,000 marketing; no partner fee). The higher marketing budget replaces some of the partner's reach; it is an estimate and is within the ₹1,50,000 cap (maximum marketing ₹25,600 at this venue/ops).

Replacement economics: the former partner mix was 180 Cold_coffee and 359 Brownie_set. At direct prices, those earn ₹82 and ₹110 per unit, a weighted **₹100.65 per replaced unit**. The central assumption is **50% replacement** of the 579.7 dry-season former partner units, funded by the extra ₹12,000 marketing and direct-only selling.

| Own plan: share of former partner units replaced | Replacement units | Contribution | Surplus |
|---|---:|---:|---:|
| 0% | 0.0 | ₹106,766.43 | **−₹41,633.57** |
| 25% | 144.9 | ₹121,353.40 | −₹27,046.60 |
| **50% (central)** | **289.9** | **₹135,940.36** | **−₹12,459.64** |
| 75% | 434.8 | ₹150,527.33 | +₹2,127.33 |
| 100% | 579.7 | ₹165,114.29 | **+₹16,714.29** |

Break-even replacement volume is **413.6 units (71.4% of former partner units; 34.5/week)**. At 50% replacement, own plan is loss-making. Even at 100% replacement, the partner plan still earns **₹12,169 more** (₹28,883 vs ₹16,714). The own plan is not the better base plan; it is the fallback if partner demand fails.

### Comparison

| | Partner base (dry-season run-rate) | Partner downside (no Music uplift) | Own plan, 50% replacement |
|---|---:|---:|---:|
| Contribution | ₹177,283.14 | ₹173,350.57 | ₹135,940.36 |
| Fixed costs | ₹1,48,400 | ₹1,48,400 | ₹1,48,400 |
| **12-week surplus** | **₹28,883.14** | **₹24,950.57** | **−₹12,459.64** |
| Partner units | 579.7 | 550.9 | 0 |
| Partner net contribution | ₹70,516.71 | ₹66,479.86 | 0 |
| Direct contribution | ₹106,766.43 | ₹106,870.71 | ₹135,940.36 |

**Choice: partner plan with SAAG.** It is the higher-surplus plan across the base, the no-Music downside, and even the optimistic 100%-replacement own case. The only reason to move to own is evidence that SAAG is not delivering partner units.

### When to switch: a Week-4 rule

Because both plans have the same fixed total and the same direct base, the partner plan beats the own fallback as long as partner net contribution exceeds the contribution from replacing 50% of former partner units with direct sales:

- Replacement contribution at 50%: 0.5 × 579.7 × ₹100.65 = ₹29,174.
- Partner contribution per unit: ₹121.64.
- **Parity volume:** ₹29,174 / ₹121.64 = **239.8 partner units over 12 weeks** (20.0/week; 6.7/evening).
- **Week-4 checkpoint:** 239.8 × 4/12 = **79.95 units**.

**Rule:** at the end of **Week 4 (Saturday 30 January 2027)**, count cumulative SAAG partner units across Weeks 1–4 (all partner bills, both menu items). If cumulative partner units are **79 or fewer** (a run-rate of ≤~20/week, projecting to ≤239 units over 12 weeks), **switch from Week 5 (Thursday 4 February 2027) to the own plan**: stop partner premium batches, move the partner fee/recovered budget and the extra ₹12,000 marketing into direct acquisition, and target replacement of at least 50% of former partner units. If cumulative partner units are 80–115, the partner plan is below break-even but still ahead of the own fallback: cut premium preparation to confirmed pre-orders, push direct repeat offers, and review at Week 6. At 115 or more, the partner plan is at or above break-even pace.

**Why this is an early-warning sign:** partner units are the single variable that separates the scenarios, and Week 4 is one-third of the way through the launch. The rule is observable from the till, uses no subjective judgement, and leaves eight weeks to recover. It is deliberately tied to the own-fallback comparison, not to zero profit: switching at 80–115 units would abandon a plan that still loses less than the fallback.

---

## 7. Menu, pricing, marketing and the first-to-repeat loop

### Menu and pricing

Keep all **eight offers** at the case menu prices. The menu is deliberately narrow; the price architecture does three things: (1) the Cold Coffee is a visible value anchor against nearby cafés, (2) the Brownie Set raises units per bill, and (3) the lower-ticket items let groups add on without discounting the hero.

| Offer | Direct price | Base cost | Direct margin | Margin % | Role |
|---|---:|---:|---:|---:|---|
| Cold_coffee | ₹139 | ₹57 | ₹82 | 59.0% | Traffic anchor; 51% below Wagh Bakri cold coffee |
| Brownie_set | ₹209 | ₹99 | ₹110 | 52.6% | Hero bundle; highest direct margin and 66.6% of partner units in pilot |
| Filter_coffee | ₹89 | ₹31 | ₹58 | 65.2% | Margin/portfolio item; priced above Udupi's ₹70, not the lead offer |
| Sandwich_set | ₹189 | ₹84 | ₹105 | 55.6% | Food attach for evening-outing groups |
| Poha_set | ₹149 | ₹55 | ₹94 | 63.1% | Local food attach; ₹4 above Wagh Bakri's Poha |
| Bun_maska_set | ₹109 | ₹35 | ₹74 | 67.9% | Low-ticket food add-on |
| Lime_soda | ₹79 | ₹27 | ₹52 | 65.8% | Non-coffee option for mixed groups |
| Chai | ₹59 | ₹21 | ₹38 | 64.4% | Lowest-ticket add-on |

Partner plan: partner's menu is only **Cold_coffee at ₹184** and **Brownie_set at ₹254** (base price + ₹45 premium), consistent with the pilot's premium terms. Direct sales remain available at direct prices through the cart. Own plan: no partner terms and no partner menu; all sales at direct prices.

### Marketing budget

Both budgets are fixed spends inside the ₹1,48,400 total. The partner plan spends **₹12,000**; the own plan spends **₹24,000**. Pilot marketing was ₹6,960 in total and its correlation with evening units was negligible (≈0.03), so the budget is concentrated on the two moments that matter: the first order and the repeat.

| Use of budget | Partner plan | Own plan | What it buys |
|---|---:|---:|---|
| Launch + Flower Show window (Weeks 1–2) | ₹5,000 | ₹8,000 | Two A-frame standees at the Atal Bridge landing, QR flyers, launch sampling; timed to the Jan 1–18 Flower Show and 6–10 pm footfall |
| First-order conversion | ₹3,500 | ₹8,000 | "Brownie + Cold Coffee = ₹209" callout vs ₹285 cold coffee nearby; QR first-order offer funded from marketing, not from menu price cuts |
| Repeat / list-building | ₹2,500 | ₹5,000 | QR → WhatsApp "river nights" list; stamp card (4 hero purchases, 5th Cold Coffee free); weekend weather/event alerts |
| Content and local discovery | ₹1,000 | ₹3,000 | Google Business Profile, geo-tagged reels, partner cross-post |
| **Total** | **₹12,000** | **₹24,000** | |

*All allocations are estimates. No marketing-driven volume uplift is included in either base P&L.*

### Winning first orders

- **Price anchor at the point of decision.** Put the comparison on the A-frame: "Cold Coffee ₹139 · Brownie + Cold Coffee ₹209" against the nearby café anchor of ₹285 for a cold coffee. The legal claim is "menu price at Wagh Bakri Tea Lounge, 2.1 km, on 24 Dec 2026", not a permanent price promise.
- **Sell the bundle, not the cheapest cup.** The Brownie Set is the hero: it gives a two-item outing purchase at ₹209, only ₹25 more than Wagh Bakri's brownie alone and below Wagh Bakri's cold coffee alone.
- **Be at the decision point.** The landing is the first/last point before people walk the riverfront or cross the bridge. A-frame, QR menu and menu cards at the landing; no dependence on walk-by discovery inside a mall.
- **Manufacture trial during the Flower Show.** First two weeks carry the launch burst; sample 30 ml cold coffee in the 6–7 pm handover and use the QR to capture the WhatsApp list.
- **SAAG cross-promotion (partner plan).** SAAG's coffee audience sees the cart as the post-workshop/pavilion stop; SAAG partner bills carry the large-order economics.

### Turning first orders into repeats

The pilot's direct repeat rate of 7.6% is the gap to close. The own plan cannot rely on partner repeat either; the partner plan has a slightly better partner repeat rate (9.7%) but still needs direct habit.

1. **Capture the list on every bill.** QR code to a WhatsApp broadcast list; first message is a screenshot of the menu and the next weekend's riverfront programming. No customer list is assumed in the base P&L; this is how one is built.
2. **Stamp card.** Four hero purchases (Cold Coffee or Brownie Set) earn the fifth Cold Coffee free; digital or paper card. The reward is funded from the repeat marketing line.
3. **Occasion-based return triggers.** Weekend Flower Show (to 18 Jan), weekend music/garba if the SRFDCL promenade programming goes live, and dry-season Saturday "brownie drop" messages. These are reasons to return, not generic discount blasts.
4. **Target line: 15% direct repeat bills by Week 12.** The pilot had 79 repeat direct bills out of 1,039 (7.6%). Lifting that to 15% adds roughly 77 repeat bills; at 1.20 units per direct bill and ₹81.48 contribution per direct unit, that is about **₹7,500 of contribution** over 12 weeks (~26% of the base partner surplus). This is an **upside illustration**, not in the base forecast.
5. **Service reliability.** Pilot mean wait was 4.7 minutes and max 7.0. Pre-batch cold coffee base and hold the 110-unit cap; use pre-orders to smooth the 7–9 pm peak. Premium waste was 34.8% of prepared portions in the pilot; partner batches should be pre-order-led so waste falls rather than rises with launch volume.

### Early-warning sign, threshold and action

| Item | Rule |
|---|---|
| **Sign** | Cumulative SAAG partner units (Cold_coffee + Brownie_set partner units) |
| **Checkpoint / threshold** | End of Week 4, Saturday **30 January 2027**: **≤79 partner units** cumulative across Weeks 1–4 |
| **Action** | Switch from **Week 5 (Thursday 4 February 2027)** to the own plan: stop partner premium production, move the partner fee/recovered budget and extra ₹12,000 marketing to direct acquisition, and replace at least 50% of former partner units |
| **Secondary review band** | 80–115 units at Week 4: below partner break-even, ahead of own fallback — cut premium batches to confirmed pre-orders, shift marketing to direct offers, review at Week 6 |
| **On-track line** | ≥116 units at Week 4 (≥342 over 12 weeks): at or above partner break-even |

This is one sign with one numerical threshold and one action. It is early enough to leave eight selling weeks, and it uses the same partner-unit count that drives every partner-plan scenario.

---

## 8. Operating calendar and risk register

**Calendar (2027):** First evening Thu **7 Jan**; Weeks 1–4 run 7–30 Jan; switch decision after Sat **30 Jan**; Week 5 starts Thu **4 Feb**; last evening Sat **27 Mar** (36 evenings). Flower Show overlap: Weeks 1–2 (to 18 Jan). The launch does not assume an EOI-driven event calendar.

| Risk | Evidence / size | Mitigation |
|---|---|---|
| SAAG does not deliver the estimated orders | Partner sales are not guaranteed; 398 bills/580 units is an estimate built from pilot run-rate | Week-4 switch rule; no guaranteed inventory; partner fee/terms only; direct channel remains 61% of contribution |
| Partner demand is event-dependent | Pilot partner contribution fell when Music/event effect is removed: launch downside ₹24,951 vs ₹28,883 | Report both; use pre-order-led premium batches; weekend programming partnerships |
| Unseasonal rain | Pilot Rain Saturdays: 103 units vs 475 on ordinary Saturdays; contribution ₹8,506 vs ₹46,051; rain cut Saturday contribution sharply | Covered cart positioning if permitted; WhatsApp pre-order/weather messages; no rain-uplift in base; dry-season window |
| Flower Show ends after Week 2 | Two of 36 evenings; no show uplift assumed | Base volume is pilot run-rate; if Weeks 1–2 overperform, treat as upside and validate run-rate after 18 Jan |
| Low direct repeat | 7.6% direct repeat, 9.7% partner repeat | QR list, stamp card, occasion triggers; target 15% as upside |
| Premium waste | 827 prepared, 539 sold; 288 leftover = ₹4,896 | Pre-order-led batches; use the first 1–2 weeks to calibrate prep; do not scale prepared premium without confirmed partner orders |
| Capacity | Base 52.4 units/evening; pilot peak 85; cap 110 | Pre-order slotting, batch service, 110-unit hard cap; peak evening test |
| Fixed-cost cap | Both plans ₹1,48,400 vs ₹1,50,000 cap | No additional fixed spend without a named trade-off; marketing ceilings are ₹13,600 partner / ₹25,600 own |
| Partner concentration / renegotiation | No single buyer in River Steps pilot; SAAG is one partner | Keep direct channel; partner fee is only ₹12,000; switch rule |

---

## 9. Sources and notes

### Local sources (all accessed 24 December 2026)

1. **The Hindu**, "Ahmedabad's Atal Bridge attracts 77.7 lakh visitors, generates ₹27 crore revenue", 5 Nov 2025 — <https://www.thehindu.com/news/national/gujarat/ahmedabads-atal-bridge-attracts-777-lakh-visitors-generates-27-crore-revenue/article70240470.ece>
2. **The Indian Express**, "Over 77.71 lakh visited Atal bridge in 3 years, generating Rs 27.7 crore – 37% of project cost", 4 Nov 2025 — <https://indianexpress.com/article/cities/ahmedabad/atal-bridge-ticket-sales-revenue-generating-project-cost-10345854/>
3. **Ahmedabad Mirror**, "Now, stay at Atal Bridge, Flower Park till midnight", 24 May 2026 — <https://www.ahmedabadmirror.com/now-stay-at-atal-bridge-and-flower-park-till-midnight/81914155.html>
4. **Gujarat Samachar (English)**, "Ahmedabad Flower Show Tickets Hiked By Rs 20; Atal Bridge Entry Now Compulsory With Ticket", 25 Nov 2026 — <https://english.gujaratsamachar.com/news/ahmedabad/ahmedabad-flower-show-tickets-hiked-by-rs-20-atal-bridge-entry-now-compulsory-with-ticket-99061425471>
5. **The Times of India**, "Lights, games, action! 940-m stretch Sabarmati promenade set to become family fun zone with hologram shows, live performances and sports hubs", 5 Nov 2026 — <https://timesofindia.indiatimes.com/city/ahmedabad/lights-games-action-940-m-stretch-sabarmati-promenade-set-to-become-family-fun-zone-with-hologram-shows-live-performances-and-sports-hubs/articleshow/135550129.cms>
6. **SRFDCL**, "Selection of Master Agency to Plan, Program and Activate the lower promenade area between Sardar Bridge and Atal Bridge of Sabarmati Riverfront West", Expression of Interest (final receipt 30 Nov 2026) — <https://www.sabarmatiriverfront.com/selection-master-agency.html>
7. **The Indian Express**, "'Food For Thought Fest': International food fest from November 13-16", 5 Nov 2025 — <https://indianexpress.com/article/cities/ahmedabad/food-for-thought-fest-international-food-fest-from-november-13-16-10348146/>
8. **Japan Meteorological Agency**, World Climate Normals, Ahmadabad station 42647 — <https://ds.data.jma.go.jp/gmd/tcc/tcc/products/climate/normal/parts/NrmMonth_e.php?stn=42647>
9. **OpenStreetMap Nominatim**, Atal Pedestrian Bridge coordinates, retrieved 24 Dec 2026 — <https://nominatim.openstreetmap.org/> (query: "Atal Bridge, Ahmedabad"; 23.0164018, 72.5755621)
10. **Swiggy** outlet pages and public restaurant search API (coordinates 23.0164, 72.5756), prices observed 24 Dec 2026:
    - Wagh Bakri Tea Lounge, Navrangpura — <https://www.swiggy.com/restaurants/wagh-bakri-tea-lounge-navrangpura-navrangpura-2-274015>
    - Udupi Shree Darshini Restaurant, Ellis Bridge — <https://www.swiggy.com/restaurants/udupi-shree-darshini-restaurant-ellis-bridge-navrangpura-63469>
    - Starbucks Coffee, Ellis Bridge — <https://www.swiggy.com/restaurants/starbucks-coffee-ellisbridge-navrangpura-762592>

### Case inputs

- `CODEX2026/Case-brief.pdf` — rules, cost assumptions, submission format.
- `CODEX2026/Data-guide.pdf` — data dictionary.
- `CODEX2026/Pilot.csv`, `CODEX2026/Menu.csv` — pilot records and menu.

### Estimates and assumptions (not observed facts)

- Launch volumes are the **dry-season pilot run-rate**, not a forecast of Atal Bridge footfall. No uplift is taken for the Flower Show, the SRFDCL EOI or the midnight access extension.
- SAAG is a **proposed** partner; its participation and order volume (579.7 partner units / ~398 partner bills over 12 weeks) are estimates and not guaranteed.
- Partner marketing of ₹12,000 and own marketing of ₹24,000 are **planned budgets**; the marketing allocations are estimates.
- Own-plan replacement of 50% of former partner units is a central assumption; the 100% case is shown as a stress test. Direct replacement margin of ₹100.65/unit uses the pilot partner mix (180 Cold_coffee + 359 Brownie_set) at direct prices.
- Ignore tax and financing. The P&L counts each cost once and keeps fixed spending within ₹1,50,000 in both plans.
- Local media prices are listed menu prices observed on 24 Dec 2026, before platform promotions/delivery fees. The 2.1 km, 0.9 km and 2.8 km distances are Swiggy last-mile travel distances from the launch coordinates.

### Reproducibility

Run from the repository root:

```bash
python analysis/step1_pilot_pnl.py
python analysis/step2_diagnostics.py
python analysis/step3_robustness.py
python analysis/step4_launch.py
```

Generated tables are in `analysis/outputs/`; research facts and source URLs are in `analysis/inputs/local_evidence.json`.

**AI-use disclosure:** AI coding and writing assistants (OpenAI Codex/ChatGPT) were used to help write and debug the analysis code, structure the research, and draft the report and deck; all sources, calculations and outputs were checked by the author, who is responsible for the final submission.
