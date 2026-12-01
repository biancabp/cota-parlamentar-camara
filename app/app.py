"""Dashboard da cota parlamentar (CEAP 2025) a partir do dataset integrado.

Rodar na raiz do projeto:
    pip install -r requirements.txt
    python app/app.py
e abrir http://127.0.0.1:8050
"""
from pathlib import Path

import pandas as pd
import plotly.graph_objects as go
from dash import Dash, Input, Output, dcc, html

ARQUIVO = Path(__file__).resolve().parent.parent / "dados" / "tratados" / "dataset_final_v2.csv"
df = pd.read_csv(ARQUIVO, encoding="utf-8-sig")

CATEGORIAS = {
    "cat_alimentacao": "Alimentação",
    "cat_aluguel_de_aeronaves": "Aluguel de aeronaves",
    "cat_aluguel_de_embarcacoes": "Aluguel de embarcações",
    "cat_aluguel_de_veiculos": "Aluguel de veículos",
    "cat_assinaturas": "Assinaturas",
    "cat_certificado_digital": "Certificado digital",
    "cat_combustivel": "Combustível",
    "cat_correios": "Correios",
    "cat_cursos_e_eventos": "Cursos e eventos",
    "cat_divulgacao": "Divulgação",
    "cat_escritorio": "Escritório",
    "cat_hospedagem": "Hospedagem",
    "cat_passagem_aerea": "Passagem aérea",
    "cat_passagens_terrestres_e_fluviais": "Passagens terrestres",
    "cat_seguranca": "Segurança",
    "cat_telefonia": "Telefonia",
    "cat_taxi_pedagio_e_estacionamento": "Táxi, pedágio e estac.",
}
COLS_CAT = [c for c in CATEGORIAS if c in df.columns]
COLS_MES = [f"mes_{m:02d}" for m in range(1, 13)]
MESES = ["jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez"]

COR = "#4a6a94"          # série única (azul acinzentado, neutro)
TEXTO = "#1a1a1a"
TEXTO_2 = "#6b7280"
GRADE = "rgba(0,0,0,0.08)"


def brl(v, curto=False):
    if curto:
        for lim, suf in [(1e9, " bi"), (1e6, " mi"), (1e3, " mil")]:
            if abs(v) >= lim:
                return f"R$ {v / lim:,.1f}{suf}".replace(",", "X").replace(".", ",").replace("X", ".")
    return f"R$ {v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def layout_base(fig, **kw):
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter, system-ui, sans-serif", color=TEXTO_2, size=11),
        margin=dict(l=8, r=12, t=4, b=4),
        hoverlabel=dict(bgcolor="#ffffff", bordercolor="#d1d5db",
                        font=dict(color=TEXTO, size=12)),
        showlegend=False,
        bargap=0.25,
        **kw,
    )
    fig.update_xaxes(gridcolor=GRADE, zeroline=False, linecolor=GRADE, automargin=True)
    fig.update_yaxes(gridcolor=GRADE, zeroline=False, linecolor=GRADE, automargin=True)
    return fig


def barras_h(rotulos, valores, extra=None):
    fig = go.Figure(go.Bar(
        x=valores, y=rotulos, orientation="h", marker=dict(color=COR, cornerradius=4),
        customdata=extra if extra is not None else [brl(v) for v in valores],
        hovertemplate="<b>%{y}</b><br>%{customdata}<extra></extra>",
    ))
    layout_base(fig)
    fig.update_xaxes(showgrid=True, tickprefix="R$ ", tickformat="~s")
    fig.update_yaxes(showgrid=False, tickfont=dict(color=TEXTO))
    return fig


def opcoes(coluna):
    return [{"label": v, "value": v} for v in sorted(df[coluna].dropna().unique())]


def card(titulo, conteudo, classe=""):
    return html.Div([html.H3(titulo), conteudo], className=f"glass card {classe}")


def kpi(id_, rotulo):
    return html.Div([html.Span(rotulo, className="kpi-rotulo"),
                     html.Span(id="kpi-" + id_, className="kpi-valor")], className="glass kpi")


def grafico(id_):
    return dcc.Graph(id=id_, config={"displayModeBar": False, "responsive": True}, className="grafico")


app = Dash(__name__, title="Cota Parlamentar 2025")
app.layout = html.Div([
    html.Header([
        html.Div([
            html.H1("Cota Parlamentar · 2025"),
            html.P("Gastos da CEAP por deputado federal — integração CSV + API + web scraping"),
        ]),
        html.Div([
            dcc.Dropdown(id="f-partido", options=opcoes("partido"), multi=True,
                         placeholder="Partido", className="filtro"),
            dcc.Dropdown(id="f-uf", options=opcoes("uf"), multi=True,
                         placeholder="Estado", className="filtro"),
        ], className="filtros"),
    ], className="glass topo"),
    html.Section([
        kpi("total", "Gasto total"),
        kpi("deputados", "Deputados"),
        kpi("despesas", "Notas lançadas"),
        kpi("media", "Média por deputado"),
        kpi("presenca", "Presença média em plenário"),
    ], className="kpis"),
    html.Section([
        card("Gasto por categoria", grafico("g-categoria")),
        card("Gasto por mês", grafico("g-mes")),
        card("Top 10 deputados", grafico("g-top")),
        card("Gasto por partido", grafico("g-partido")),
        card("Gasto médio por deputado, por estado", grafico("g-uf")),
        card("Presença em plenário × gasto", grafico("g-presenca")),
    ], className="grade"),
], className="pagina")


@app.callback(
    [Output("kpi-" + k, "children") for k in ["total", "deputados", "despesas", "media", "presenca"]]
    + [Output(g, "figure") for g in ["g-categoria", "g-mes", "g-top", "g-partido", "g-uf", "g-presenca"]],
    Input("f-partido", "value"),
    Input("f-uf", "value"),
)
def atualizar(partidos, ufs):
    d = df
    if partidos:
        d = d[d["partido"].isin(partidos)]
    if ufs:
        d = d[d["uf"].isin(ufs)]

    if d.empty:
        vazio = layout_base(go.Figure())
        vazio.add_annotation(text="Sem dados para o filtro", showarrow=False, font=dict(color=TEXTO_2))
        vazio.update_xaxes(visible=False)
        vazio.update_yaxes(visible=False)
        return ["—"] * 5 + [vazio] * 6

    presenca = d["pct_presenca_plenario"].mean()
    kpis = [
        brl(d["gasto_total"].sum(), curto=True),
        f"{len(d):,}".replace(",", "."),
        f"{int(d['qtd_despesas'].sum()):,}".replace(",", "."),
        brl(d["gasto_total"].mean(), curto=True),
        f"{presenca:.1f}%".replace(".", ",") if pd.notna(presenca) else "—",
    ]

    # categorias: top 8 + "Outras"
    cat = d[COLS_CAT].sum().rename(CATEGORIAS).sort_values(ascending=False)
    cat = pd.concat([cat.head(8), pd.Series({"Outras": cat.iloc[8:].sum()})]) if len(cat) > 8 else cat
    cat = cat[cat > 0].iloc[::-1]
    g_cat = barras_h(cat.index, cat.values)

    mes = d[COLS_MES].sum()
    g_mes = layout_base(go.Figure(go.Scatter(
        x=MESES, y=mes.values, mode="lines+markers", line=dict(color=COR, width=2),
        marker=dict(size=8, color=COR, line=dict(color="#ffffff", width=2)),
        fill="tozeroy", fillcolor="rgba(74,106,148,0.12)",
        customdata=[brl(v) for v in mes.values],
        hovertemplate="<b>%{x}</b><br>%{customdata}<extra></extra>",
    )), hovermode="x unified")
    g_mes.update_yaxes(tickprefix="R$ ", tickformat="~s", rangemode="tozero")
    g_mes.update_xaxes(showgrid=False)

    top = d.nlargest(10, "gasto_total").iloc[::-1]
    g_top = barras_h(top["nome"] + " (" + top["partido"] + "-" + top["uf"] + ")", top["gasto_total"].values)

    part = d.groupby("partido")["gasto_total"].agg(["sum", "size"]).sort_values("sum", ascending=False).head(12)
    g_part = layout_base(go.Figure(go.Bar(
        x=part.index, y=part["sum"], marker=dict(color=COR, cornerradius=4),
        customdata=[f"{brl(s)}<br>{n} deputados" for s, n in zip(part["sum"], part["size"])],
        hovertemplate="<b>%{x}</b><br>%{customdata}<extra></extra>",
    )))
    g_part.update_yaxes(tickprefix="R$ ", tickformat="~s")
    g_part.update_xaxes(showgrid=False, tickfont=dict(color=TEXTO), tickangle=-40)

    uf = d.groupby("uf")["gasto_total"].agg(["mean", "size"]).sort_values("mean", ascending=False)
    g_uf = layout_base(go.Figure(go.Bar(
        x=uf.index, y=uf["mean"], marker=dict(color=COR, cornerradius=4),
        customdata=[f"{brl(m)} por deputado<br>{n} deputados" for m, n in zip(uf["mean"], uf["size"])],
        hovertemplate="<b>%{x}</b><br>%{customdata}<extra></extra>",
    )))
    g_uf.update_yaxes(tickprefix="R$ ", tickformat="~s")
    g_uf.update_xaxes(showgrid=False, tickfont=dict(color=TEXTO, size=10), tickangle=-90)

    p = d.dropna(subset=["pct_presenca_plenario"])
    g_pres = layout_base(go.Figure(go.Scatter(
        x=p["pct_presenca_plenario"], y=p["gasto_total"], mode="markers",
        marker=dict(size=8, color=COR, opacity=0.7, line=dict(color="#ffffff", width=1)),
        customdata=list(zip(p["nome"] + " (" + p["partido"] + "-" + p["uf"] + ")",
                            [brl(v) for v in p["gasto_total"]])),
        hovertemplate="<b>%{customdata[0]}</b><br>Presença: %{x:.1f}%<br>Gasto: %{customdata[1]}<extra></extra>",
    )))
    g_pres.update_xaxes(ticksuffix="%", title=dict(text="presença em plenário", font=dict(size=10)))
    g_pres.update_yaxes(tickprefix="R$ ", tickformat="~s")

    return kpis + [g_cat, g_mes, g_top, g_part, g_uf, g_pres]


if __name__ == "__main__":
    app.run(debug=False)
