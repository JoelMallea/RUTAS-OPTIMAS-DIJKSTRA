import math
import dash
from dash import dcc, html, Input, Output, State
import plotly.graph_objects as go
from data.capitales import CAPITALES, CONEXIONES
from logic.dijkstra import encontrar_ruta_corta
from logic.haversine import calcular_distancia

external_stylesheets = ['https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&display=swap']
app = dash.Dash(__name__, external_stylesheets=external_stylesheets)
app.title = "Rutas Perú – Optimización"

ciudades = sorted(CAPITALES.keys())
opciones = [{'label': c, 'value': c} for c in ciudades]

def puntos_flecha(lat1, lon1, lat2, lon2, tam=0.4, ang=30):
    px = lat1 + (lat2 - lat1) * 0.65
    py = lon1 + (lon2 - lon1) * 0.65
    dx, dy = lat1 - lat2, lon1 - lon2
    base = math.atan2(dy, dx)
    a1, a2 = base + math.radians(ang), base - math.radians(ang)
    return (px, py,
            px + tam * math.cos(a1), py + tam * math.sin(a1),
            px + tam * math.cos(a2), py + tam * math.sin(a2))

app.index_string = '''<!DOCTYPE html>
<html lang="es"><head>
{%metas%}<title>Rutas Perú</title>{%favicon%}{%css%}
<style>
*{box-sizing:border-box}
body{margin:0;padding:0;font-family:"Inter",sans-serif;background:#0f172a;color:#e2e8f0;overflow:hidden;height:100vh}
.panel{position:fixed;top:0;left:0;width:360px;height:100vh;background:rgba(15,23,42,0.95);border-right:1px solid rgba(255,255,255,0.06);z-index:50;display:flex;flex-direction:column;padding:24px 20px;overflow-y:auto}
.panel::-webkit-scrollbar{width:4px}.panel::-webkit-scrollbar-thumb{background:rgba(255,255,255,0.1);border-radius:2px}
.title{font-size:18px;font-weight:700;margin-bottom:24px;background:linear-gradient(90deg,#3b82f6,#06b6d4);-webkit-background-clip:text;-webkit-text-fill-color:transparent}
.fg{margin-bottom:14px}.fl{font-size:11px;font-weight:600;color:#94a3b8;text-transform:uppercase;letter-spacing:.8px;margin-bottom:5px;display:block}
.Select-control{background:rgba(30,41,59,.8)!important;border:1px solid rgba(255,255,255,.1)!important;border-radius:8px!important;min-height:38px!important}
.Select-value-label,.Select-placeholder{color:#cbd5e1!important;font-size:13px!important}.has-value .Select-value-label{color:#f1f5f9!important}
.Select-menu-outer{background:#1e293b!important;border:1px solid rgba(255,255,255,.1)!important;border-radius:8px!important;box-shadow:0 12px 32px rgba(0,0,0,.5)!important}
.Select-option{color:#e2e8f0!important;padding:8px 12px!important}.Select-option.is-focused{background:rgba(59,130,246,.2)!important}.Select-option.is-selected{background:#3b82f6!important}
.Select-arrow-zone .Select-arrow{border-color:#64748b transparent transparent!important}
.btn{width:100%;padding:11px 0;border:none;border-radius:10px;font-family:"Inter",sans-serif;font-size:13px;font-weight:600;cursor:pointer;color:#fff;background:linear-gradient(135deg,#3b82f6,#06b6d4);box-shadow:0 4px 14px rgba(59,130,246,.3);transition:all .2s}
.btn:hover{box-shadow:0 6px 20px rgba(59,130,246,.5);transform:translateY(-1px)}
.div{border:none;border-top:1px solid rgba(255,255,255,.06);margin:18px 0}
.sc{font-size:13px;font-weight:600;color:#f1f5f9}.sd{font-size:11px;color:#64748b;margin-top:1px}
.tc{margin-top:12px;padding:14px;border-radius:10px;text-align:center;background:rgba(59,130,246,.08);border:1px solid rgba(59,130,246,.15)}
.tv{font-size:26px;font-weight:800;color:#3b82f6}.tl{font-size:10px;text-transform:uppercase;letter-spacing:1px;color:#64748b;margin-top:2px}
</style></head><body>{%app_entry%}<footer>{%config%}{%scripts%}{%renderer%}</footer></body></html>'''

app.layout = html.Div([
    html.Div([
        dcc.Graph(id='mapa', style={'height': '100vh', 'width': '100vw'}, config={'displayModeBar': False})
    ], style={'position': 'fixed', 'top': 0, 'left': 0, 'zIndex': 0}),
    html.Div([
        html.Div("🗺 Optimizador de Rutas", className='title'),
        html.Div([html.Label('Origen', className='fl'), dcc.Dropdown(id='ori', options=opciones, placeholder='Seleccionar...')], className='fg'),
        html.Div([html.Label('Destino', className='fl'), dcc.Dropdown(id='dst', options=opciones, placeholder='Seleccionar...')], className='fg'),
        html.Button('Calcular Ruta', id='btn', n_clicks=0, className='btn'),
        html.Hr(className='div'),
        html.Div(id='res', style={'flex': '1', 'overflowY': 'auto'}),
    ], className='panel'),
])

def dibujar_flechas(fig, ruta, color):
    """Dibuja líneas con puntas de flecha entre las ciudades de la ruta."""
    for i in range(len(ruta) - 1):
        lat1, lon1 = CAPITALES[ruta[i]]
        lat2, lon2 = CAPITALES[ruta[i + 1]]
        # Línea del tramo
        fig.add_trace(go.Scattergeo(
            lon=[lon1, lon2], lat=[lat1, lat2], mode='lines',
            line=dict(width=5, color=color), hoverinfo='skip', showlegend=False
        ))
        # Punta de flecha
        pl, pp, a1l, a1p, a2l, a2p = puntos_flecha(lat1, lon1, lat2, lon2)
        fig.add_trace(go.Scattergeo(
            lon=[a1p, pp, a2p], lat=[a1l, pl, a2l], mode='lines',
            line=dict(width=4, color=color), hoverinfo='skip', showlegend=False
        ))
    # Marcadores
    for i, c in enumerate(ruta):
        la, lo = CAPITALES[c]
        if i == 0:
            mc, ms = '#22c55e', 14
        elif i == len(ruta) - 1:
            mc, ms = '#ef4444', 14
        else:
            mc, ms = '#ffffff', 9
        fig.add_trace(go.Scattergeo(
            lon=[lo], lat=[la], text=[c], mode='markers+text',
            marker=dict(size=ms, color=mc), textposition='top center',
            textfont=dict(size=11, color=mc, family='Inter'),
            hoverinfo='text', showlegend=False
        ))

def panel_ruta(ruta, color):
    """Genera el panel lateral con el detalle tramo por tramo."""
    ui = []
    acum = 0.0
    ui.append(html.Div([
        html.Div(f"⬤ {ruta[0]} (Origen)", className='sc', style={'color': '#22c55e'}),
    ], style={'marginBottom': '12px', 'paddingLeft': '12px', 'borderLeft': '3px solid #22c55e'}))

    for i in range(1, len(ruta)):
        l1, o1 = CAPITALES[ruta[i - 1]]
        l2, o2 = CAPITALES[ruta[i]]
        d = calcular_distancia(l1, o1, l2, o2)
        acum += d
        il = i == len(ruta) - 1
        bc = '#ef4444' if il else color
        lb = 'Destino final' if il else f'Acumulado: {acum:.0f} km'
        nombre = f"⬤ {ruta[i]} (Destino)" if il else ruta[i]
        ui.append(html.Div([
            html.Div(nombre, className='sc', style={'color': bc if il else '#f1f5f9'}),
            html.Div(f'+{d:.0f} km  ·  {lb}', className='sd')
        ], style={'marginBottom': '12px', 'paddingLeft': '12px', 'borderLeft': f'3px solid {bc}'}))

    r, g, b = int(color[1:3], 16), int(color[3:5], 16), int(color[5:7], 16)
    ui.append(html.Div([
        html.Div(f'{acum:.0f} km', className='tv', style={'color': color}),
        html.Div('Distancia total', className='tl'),
    ], className='tc',
       style={'background': f'rgba({r},{g},{b},.08)', 'border': f'1px solid rgba({r},{g},{b},.15)'}))
    return ui

@app.callback(
    [Output('mapa', 'figure'), Output('res', 'children')],
    [Input('btn', 'n_clicks')],
    [State('ori', 'value'), State('dst', 'value')]
)
def run(nc, ori, dst):
    fig = go.Figure()

    # Puntos base de todas las capitales
    fig.add_trace(go.Scattergeo(
        lon=[CAPITALES[c][1] for c in ciudades],
        lat=[CAPITALES[c][0] for c in ciudades],
        text=ciudades, mode='markers+text',
        marker=dict(size=5, color='#94a3b8'),
        textposition='top center',
        textfont=dict(size=9, color='#94a3b8', family='Inter'),
        hoverinfo='text', showlegend=False
    ))

    ui = []

    if nc and nc > 0:
        if not ori or not dst or ori == dst:
            ui.append(html.P("Selecciona origen y destino diferentes.",
                             style={'color': '#fbbf24', 'textAlign': 'center', 'fontSize': '13px'}))
        else:
            ruta, _ = encontrar_ruta_corta(ori, dst, CAPITALES, CONEXIONES)
            if ruta and len(ruta) >= 2:
                dibujar_flechas(fig, ruta, '#ef4444')
                ui = panel_ruta(ruta, '#3b82f6')
            else:
                ui.append(html.P("No se encontró ruta.", style={'color': '#f87171', 'textAlign': 'center'}))

    # Configuración del mapa
    fig.update_geos(
        scope='south america',
        showland=True, landcolor='#1e293b',
        showocean=True, oceancolor='#0f172a',
        showcountries=True, countrycolor='#334155',
        showcoastlines=True, coastlinecolor='#334155',
        showlakes=False, bgcolor='#0f172a',
        center=dict(lat=-9.5, lon=-75.5),
        projection_scale=4.5, projection_type='mercator',
    )
    fig.update_layout(
        margin=dict(l=0, r=0, t=0, b=0),
        showlegend=False,
        paper_bgcolor='#0f172a',
        plot_bgcolor='#0f172a',
        geo=dict(bgcolor='#0f172a'),
    )
    return fig, ui


if __name__ == '__main__':
    app.run_server(debug=False, port=8052)
