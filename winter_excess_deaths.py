"""Excess winter deaths in Ireland 2005-2018 from CSO monthly deaths (PxStat VSD01), cross-checked with VSA13 annual registrations.
Independent learning exercise on public data. Run: python winter_excess_deaths.py (pandas, matplotlib, theme.py)."""
import calendar, os, urllib.request, pandas as pd, theme as T
API = "https://ws.cso.ie/public/api.restful/PxStat.Data.Cube_API.ReadDataset/%s/CSV/1.0/en"
if not os.path.exists("VSD01.csv"): urllib.request.urlretrieve(API % "VSD01", "VSD01.csv")
d = pd.read_csv("VSD01.csv", encoding="utf-8-sig")
mon = list(calendar.month_name)[1:]
d["m"] = d["Month of Occurrence"].map({m: i + 1 for i, m in enumerate(mon)})
d["days"] = [calendar.monthrange(y, m)[1] for y, m in zip(d.Year, d.m)]
d["rate"] = d.VALUE / d.days                                  # deaths per day, so short months are not understated
# Winter = Dec (year-1) to Mar (year). Reference = the other 8 months: Apr-Jul of that year and Aug-Nov of that year.
rows = []
for y in range(2006, 2019):
    w = d[((d.Year == y - 1) & (d.m == 12)) | ((d.Year == y) & (d.m <= 3))]
    r = d[(d.Year == y) & (d.m >= 4) & (d.m <= 11)]
    w_rate = w.VALUE.sum() / w.days.sum(); r_rate = r.VALUE.sum() / r.days.sum()
    rows.append(dict(winter=f"{y-1}/{str(y)[2:]}", winter_deaths=int(w.VALUE.sum()), per_day_winter=round(w_rate, 1), per_day_rest=round(r_rate, 1),
                     excess_pct=round(100 * (w_rate / r_rate - 1), 1), excess_deaths=round((w_rate - r_rate) * w.days.sum())))
t = pd.DataFrame(rows); t.to_csv("winter_excess_deaths.csv", index=False); print(t.to_string(index=False))
print("mean excess %", round(t.excess_pct.mean(), 1), "| 2017/18:", t.excess_pct.iloc[-1], "| lowest:", t.loc[t.excess_pct.idxmin(), ["winter", "excess_pct"]].tolist())
# Check: monthly sums against annual deaths occurring (VSA111, both sexes, all ages)
if not os.path.exists("VSA111.csv"): urllib.request.urlretrieve(API % "VSA111", "VSA111.csv")
v = pd.read_csv("VSA111.csv", encoding="utf-8-sig"); v = v[(v["Age at Death"] == "All ages") & (v.Sex == "Both sexes")].set_index("Year").VALUE
ann = d.groupby("Year").VALUE.sum(); chk = (ann - v.reindex(ann.index)).dropna()
print("months minus VSA111 annual, by year:", chk.astype(int).to_dict())
t["extra_per_day"] = (t.per_day_winter - t.per_day_rest).round(1); t.to_csv("winter_excess_deaths.csv", index=False)
f = T.fig(); T.header(f, "Project 13  |  CSO monthly deaths, winters 2005/06 to 2017/18", f"Winter adds {t.extra_per_day.min():.0f} to {t.extra_per_day.max():.0f} deaths a day")
ax = f.add_axes([.07, .16, .60, .60])
hi = t.excess_pct.idxmax(); cols = [T.HI if i == hi else T.ACC for i in range(len(t))]
ax.bar(range(len(t)), t.excess_pct, color=cols, width=.7)
for i, v in enumerate(t.excess_pct): ax.text(i, v + .5, f"{v:.0f}", ha="center", color=T.TXT, fontsize=13, fontweight="bold")
ax.set_xticks(range(len(t))); ax.set_xticklabels([w[2:] for w in t.winter], fontsize=10); ax.set_yticks([]); ax.grid(False); ax.set_ylim(0, t.excess_pct.max() * 1.18)
ax.set_title("Winter (Dec-Mar) deaths per day, % above the other eight months", color=T.TXT, fontsize=13, loc="left")
T.big(f, .72, .80, f"+{t.excess_pct.mean():.0f}%", "average winter vs the rest of\nthe year (per day)", T.ACC)
T.big(f, .72, .46, f"+{t.excess_pct.max():.0f}%", f"worst winter, {t.winter[hi]}\n(about {int(t.excess_deaths[hi]):,} extra deaths)", T.HI)
T.footer(f, "Source: CSO table VSD01. Deaths per day to adjust for month length. Winter = Dec to Mar.")
f.savefig("winter_excess_deaths_chart.png", dpi=150); f.savefig("/downloads/theme/p13_post.png")
