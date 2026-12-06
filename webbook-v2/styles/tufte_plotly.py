"""
Plotly version of tufte.mplstyle.

Importing this module registers a Plotly template called "tufte".

    import tufte_plotly                      # registers the template
    fig = px.line(df, x="x", y="y", template="tufte")

    import plotly.io as pio
    pio.templates.default = "tufte"          # use it for every figure
"""
import plotly.graph_objects as go
import plotly.io as pio

TUFTE_COLORS = ["#000000", "#1f77b4", "#ff7f0e", "#2ca02c", "#d62728", "#9467bd",
                "#8c564b", "#e377c2", "#7f7f7f", "#bcbd22", "#17becf"]
SERIF = "Palatino, 'Palatino Linotype', 'Latin Modern Roman', 'Book Antiqua', Georgia, 'Times New Roman', serif"

_axis = dict(
    showline=False,          # axes.linewidth: 0 -> no axis lines
    showgrid=False,          # matplotlib has no grid by default
    zeroline=False,
    ticks="outside", ticklen=4, tickwidth=0.8, tickcolor="black",
    title=dict(standoff=6),
)

pio.templates["tufte"] = go.layout.Template(
    layout=dict(
        font=dict(family=SERIF, size=11, color="black"),
        colorway=TUFTE_COLORS,                        # axes.prop_cycle
        width=400, height=300,                        # figure.figsize 4x3 at 100 dpi
        margin=dict(l=50, r=10, t=30, b=40),          # stands in for figure.autolayout
        paper_bgcolor="white", plot_bgcolor="white",
        xaxis=_axis, yaxis=_axis,
        legend=dict(bgcolor="rgba(0,0,0,0)", borderwidth=0),  # legend.frameon: False
        hoverlabel=dict(font_family=SERIF),
    ),
    data=dict(scatter=[go.Scatter(line=dict(width=1))]),    # lines.linewidth: 1
)
