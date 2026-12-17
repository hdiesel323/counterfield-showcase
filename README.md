![Counterfield project illustration](header.svg)

# Counterfield

**A campaign promises delivery within 48 hours. Would you sign off?**

Counterfield helps teams rehearse audience reactions, check supporting evidence and decide what to test next. I built this small example around a decision that often gets lost in copy review. How much of the promise can we defend?

## Four deliveries, three possible claims

A fictional courier ran a pilot. Three East deliveries took 29, 44 and 48 hours. One West delivery took 51 hours. Nobody tested North.

| Proposed scope | Decision | Evidence |
|---|---|---|
| East and West | Hold | The West delivery missed the deadline by three hours. |
| East and North | Hold | No North deliveries were observed. |
| East pilot results | Report | All three observed East deliveries arrived within 48 hours. |

**Copy I would approve** — “All three East deliveries in our pilot arrived within 48 hours.”

A failed test and a missing test demand different follow-ups. Investigate the late delivery in West. Collect evidence in North. Neither result justifies a blanket guarantee.

## Try the decision

Run from the repository root with Python 3.10 or newer. The demo uses the standard library and synthetic data. No accounts, network calls or dependencies to install.

```sh
python3 demo.py
```

```text
East + West | HOLD | 1 over 48 hours
East + North | HOLD | untested route North
East | REPORT | 3/3 within 48 hours in this trial
```

Change the West result from 51 to 48 and rerun. The first decision changes. North still has no evidence.

## Design choice

The example separates the **scope** of the claim from the **strength** of the evidence. It reports observed counts and avoids predicting future delivery rates from a tiny sample. The broader research and audience simulation workflow stays private.

[Explore Counterfield](https://counterfield.pages.dev/)

---

[HD · More projects](https://github.com/hdiesel323#more-open-source-projects) · [futr.work](https://futr.work)
