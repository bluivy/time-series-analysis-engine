import plotly.io as pio
import plotly.graph_objects as go


MIDNIGHT_INDIGO = [
    "#6366B8",
    "#397D91",
    "#A78BCA",
    "#4338CA",
    "#64748B",
    "#818CF8",
    "#C084FC",
    "#0E7490"
]


def apply_theme():
    template = go.layout.Template(
        pio.templates["plotly_white"]
    )

    template.layout.update(
        colorway=MIDNIGHT_INDIGO,
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font=dict(color="#252542"),
        xaxis=dict(
            gridcolor="#E5E5F0",
            zerolinecolor="#D1D1E5"
        ),
        yaxis=dict(
            gridcolor="#E5E5F0",
            zerolinecolor="#D1D1E5"
        )
    )

    pio.templates["midnight_indigo"] = template
    pio.templates.default = "midnight_indigo"