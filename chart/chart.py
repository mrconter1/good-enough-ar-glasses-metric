import plotly.graph_objects as go
from datetime import date

# "side" says where the label sits, so close neighbours do not collide.
devices = [
    {"name": "TCL RayNeo X2", "date": date(2024, 5, 1),  "score": 0.16, "side": "top"},
    {"name": "INMO Air3",     "date": date(2025, 11, 1), "score": 0.19, "side": "left"},
    {"name": "RayNeo X3 Pro", "date": date(2025, 12, 1), "score": 0.19, "side": "right"},
    {"name": "Snap Specs",    "date": date(2026, 12, 1), "score": 0.10, "side": "bottom"},
]
START, END = date(2024, 1, 1), date(2027, 4, 1)
UPDATED = date(2026, 12, 26)  # the best-so-far line stops here

SURFACE = "#191919"
INK     = "#efefef"
MUTED   = "#9c9c9c"
GRID    = "#2e2e2e"
BLUE    = "#338ced"
FONT    = "Inter, Segoe UI, Arial, sans-serif"

# The best score so far: a step up each time a device beats all earlier ones.
devices.sort(key=lambda d: d["date"])
best = 0
best_x, best_y = [], []
for d in devices:
    if d["score"] > best:
        best = d["score"]
        best_x.append(d["date"])
        best_y.append(best)
best_x.append(UPDATED)
best_y.append(best)

fig = go.Figure()
fig.add_trace(go.Scatter(
    x=best_x, y=best_y, mode="lines",
    line=dict(color=BLUE, width=2, shape="hv"),
    fill="tozeroy", fillcolor="rgba(51,140,237,0.12)",
))
fig.add_trace(go.Scatter(
    x=[d["date"] for d in devices], y=[d["score"] for d in devices], mode="markers",
    marker=dict(color=BLUE, size=13, line=dict(color=SURFACE, width=2)),
    cliponaxis=False,
))

LABEL = {
    "top":    dict(xanchor="center", yanchor="bottom", yshift=10),
    "bottom": dict(xanchor="center", yanchor="top",    yshift=-9),
    "left":   dict(xanchor="right",  yanchor="bottom", yshift=10, xshift=8),
    "right":  dict(xanchor="left",   yanchor="bottom", yshift=10, xshift=-8),
}
for d in devices:
    fig.add_annotation(
        x=d["date"], y=d["score"], showarrow=False,
        text=f"{d['name']} <b>{d['score']:.2f}</b>",
        font=dict(size=16, color=INK), **LABEL[d["side"]],
    )

fig.add_hline(y=1.0, line=dict(color=INK, width=2, dash="dash"))
fig.add_annotation(x=START, y=1.0, showarrow=False, text="<b>Good enough</b> 1.0",
                   xanchor="left", yanchor="bottom", yshift=5, font=dict(size=17, color=INK))
fig.add_annotation(x=UPDATED, y=best, showarrow=False, text="best so far",
                   xanchor="right", yanchor="bottom", yshift=4, font=dict(size=15, color=MUTED))

fig.update_layout(
    plot_bgcolor=SURFACE, paper_bgcolor=SURFACE, showlegend=False,
    font=dict(family=FONT, color=INK),
    title=dict(
        text=f"The best AR glasses are {best / 1.0:.0%} of the way to good enough",
        subtitle=dict(text="Score of each device by release date, set by its weakest spec",
                      font=dict(size=16, color=MUTED)),
        font=dict(size=23), x=0, xref="paper", xanchor="left", y=0.94, yanchor="top",
    ),
    xaxis=dict(range=[START, END], showgrid=False, linecolor="#555", showline=True,
               tickvals=[date(y, 1, 1) for y in (2024, 2025, 2026, 2027)], tickformat="%Y",
               tickfont=dict(size=16, color=MUTED)),
    yaxis=dict(range=[0, 1.12], tickvals=[0, 0.5, 1], tickformat=".2~f",
               gridcolor=GRID, zeroline=False, tickfont=dict(size=16, color=MUTED)),
    margin=dict(l=55, r=35, t=95, b=45), width=960, height=540,
)

fig.write_image("chart/chart.png", scale=2)
print("chart.png written")
