"""TruthLens AI 2.0 — Plotly chart builders (v3 design tokens)."""
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd

_BASE = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(family="Inter, sans-serif", color="#94A3B8"),
    margin=dict(l=0, r=0, t=30, b=0),
)


def make_gauge_chart(score: int, title: str, color: str = "#3B82F6") -> go.Figure:
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=score,
        title={"text": title, "font": {"size": 12, "color": "#94A3B8"}},
        number={"suffix": "%", "font": {"size": 28, "color": "#F8FAFC", "family": "Space Grotesk"}},
        gauge={
            "axis": {"range": [0, 100], "tickfont": {"color": "#475569"}, "tickwidth": 1},
            "bar": {"color": color, "thickness": 0.65},
            "bgcolor": "rgba(255,255,255,0.02)",
            "bordercolor": "rgba(255,255,255,0.05)",
            "steps": [
                {"range": [0, 40],  "color": "rgba(16,185,129,0.07)"},
                {"range": [40, 70], "color": "rgba(245,158,11,0.07)"},
                {"range": [70, 100],"color": "rgba(239,68,68,0.07)"},
            ],
            "threshold": {"line": {"color": color, "width": 2}, "thickness": 0.8, "value": score},
        },
    ))
    fig.update_layout(height=210, **_BASE)
    return fig


def make_radar_chart(scores: dict) -> go.Figure:
    cats = list(scores.keys())
    vals = list(scores.values())
    vals.append(vals[0])
    cats.append(cats[0])
    fig = go.Figure(go.Scatterpolar(
        r=vals, theta=cats, fill="toself",
        fillcolor="rgba(59,130,246,0.12)",
        line=dict(color="#3B82F6", width=2),
        marker=dict(color="#60A5FA", size=6),
    ))
    fig.update_layout(
        polar=dict(
            bgcolor="rgba(255,255,255,0.02)",
            radialaxis=dict(
                visible=True, range=[0, 100],
                gridcolor="rgba(255,255,255,0.06)",
                tickfont=dict(color="#475569", size=10),
            ),
            angularaxis=dict(
                gridcolor="rgba(255,255,255,0.06)",
                tickfont=dict(color="#94A3B8", size=11),
            ),
        ),
        showlegend=False,
        height=280,
        **_BASE,
    )
    return fig


def make_bar_chart(labels: list, values: list, title: str = "") -> go.Figure:
    colors = []
    for v in values:
        if v >= 70:
            colors.append("#EF4444")
        elif v >= 40:
            colors.append("#F59E0B")
        else:
            colors.append("#3B82F6")

    fig = go.Figure(go.Bar(
        x=labels, y=values,
        marker=dict(color=colors, opacity=0.85,
                    line=dict(color="rgba(255,255,255,0.06)", width=1)),
        text=[f"{v}%" for v in values],
        textposition="outside",
        textfont=dict(color="#94A3B8", size=11),
    ))
    fig.update_layout(
        title=dict(text=title, font=dict(size=13, color="#94A3B8")) if title else {},
        xaxis=dict(gridcolor="rgba(255,255,255,0.05)", tickfont=dict(color="#94A3B8")),
        yaxis=dict(range=[0, 115], gridcolor="rgba(255,255,255,0.05)",
                   tickfont=dict(color="#94A3B8")),
        height=260, **_BASE,
    )
    return fig


def make_history_line_chart(history: list) -> go.Figure | None:
    if not history:
        return None
    df = pd.DataFrame(history)
    fig = go.Figure(go.Scatter(
        x=df["label"], y=df["fake_score"],
        mode="lines+markers",
        line=dict(color="#3B82F6", width=2.5, shape="spline"),
        marker=dict(color="#60A5FA", size=8,
                    line=dict(color="#2563EB", width=2)),
        fill="tozeroy",
        fillcolor="rgba(59,130,246,0.07)",
    ))
    fig.update_layout(
        xaxis=dict(gridcolor="rgba(255,255,255,0.05)", tickfont=dict(color="#94A3B8")),
        yaxis=dict(range=[0, 105], gridcolor="rgba(255,255,255,0.05)",
                   tickfont=dict(color="#94A3B8")),
        height=240, **_BASE,
    )
    return fig


def make_daily_trend_chart(daily: list) -> go.Figure | None:
    if not daily:
        return None
    df = pd.DataFrame(daily, columns=["date", "count"])
    fig = go.Figure(go.Bar(
        x=df["date"], y=df["count"],
        marker=dict(color="#3B82F6", opacity=0.80,
                    line=dict(color="rgba(96,165,250,0.3)", width=1)),
    ))
    fig.add_trace(go.Scatter(
        x=df["date"], y=df["count"],
        mode="lines", line=dict(color="#06B6D4", width=2, shape="spline"),
    ))
    fig.update_layout(
        xaxis=dict(gridcolor="rgba(255,255,255,0.04)", tickfont=dict(color="#94A3B8")),
        yaxis=dict(gridcolor="rgba(255,255,255,0.04)", tickfont=dict(color="#94A3B8")),
        showlegend=False, height=260, **_BASE,
    )
    return fig


def make_donut_chart(labels: list, values: list, title: str = "") -> go.Figure:
    colors = ["#3B82F6", "#8B5CF6", "#06B6D4", "#10B981", "#F59E0B", "#EF4444"]
    fig = go.Figure(go.Pie(
        labels=labels, values=values,
        hole=0.62, marker=dict(colors=colors[:len(labels)],
                               line=dict(color="rgba(2,8,23,0.6)", width=3)),
        textfont=dict(color="#94A3B8", size=11),
    ))
    fig.update_layout(
        title=dict(text=title, font=dict(size=12, color="#94A3B8")) if title else {},
        legend=dict(font=dict(color="#94A3B8"), bgcolor="rgba(0,0,0,0)"),
        height=260, **_BASE,
    )
    return fig
