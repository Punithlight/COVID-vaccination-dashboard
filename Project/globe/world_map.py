import pandas as pd
import plotly.graph_objects as go
import json

# Load data
latest = pd.read_csv('Project/outputs/country_latest_snapshot.csv')
latest = latest[latest['iso_code'].notna()]
latest = latest[latest['iso_code'].str.len() == 3]
latest['people_fully_vaccinated_per_hundred'] = latest['people_fully_vaccinated_per_hundred'].fillna(0)
latest['total_vaccinations'] = latest['total_vaccinations'].fillna(0)
latest['vaccines'] = latest['vaccines'].fillna('Unknown')
latest['pct'] = latest['people_fully_vaccinated_per_hundred'].round(1)

def fmt(n):
    if n >= 1e9: return f'{n/1e9:.2f}B'
    if n >= 1e6: return f'{n/1e6:.1f}M'
    if n >= 1e3: return f'{n/1e3:.0f}K'
    return str(int(n))

latest['total_fmt'] = latest['total_vaccinations'].apply(fmt)

# Hover text
latest['hover'] = (
    '<b>' + latest['country'] + '</b><br>' +
    'Fully Vaccinated: <b>' + latest['pct'].astype(str) + '%</b><br>' +
    'Total Doses: <b>' + latest['total_fmt'] + '</b><br>' +
    'Vaccines: ' + latest['vaccines'].str[:50]
)

# --- TOP 10 country coordinates for arc lines ---
top_coords = {
    'China':         (35.86, 104.19),
    'India':         (20.59, 78.96),
    'United States': (37.09, -95.71),
    'Brazil':        (-14.23, -51.92),
    'Indonesia':     (-0.78, 113.92),
    'Japan':         (36.20, 138.25),
    'Bangladesh':    (23.68, 90.35),
    'Pakistan':      (30.37, 69.34),
    'Vietnam':       (14.05, 108.27),
    'Mexico':        (23.63, -102.55),
}

fig = go.Figure()

# --- LAYER 1: Choropleth base map ---
fig.add_trace(go.Choropleth(
    locations=latest['iso_code'],
    z=latest['pct'],
    text=latest['hover'],
    hovertemplate='%{text}<extra></extra>',
    colorscale=[
        [0.0,  '#0D1B2A'],
        [0.15, '#0A3D5C'],
        [0.35, '#0A5C7A'],
        [0.55, '#007EA0'],
        [0.75, '#00B4D8'],
        [1.0,  '#90E0EF'],
    ],
    zmin=0,
    zmax=100,
    marker_line_color='rgba(0,180,216,0.25)',
    marker_line_width=0.4,
    showscale=True,
    colorbar=dict(
        title=dict(text='Fully Vacc. %', font=dict(color='#90E0EF', size=12)),
        tickfont=dict(color='#90E0EF', size=10),
        bgcolor='rgba(10,14,26,0.7)',
        bordercolor='rgba(0,180,216,0.3)',
        borderwidth=1,
        thickness=12,
        len=0.5,
        x=1.01,
        y=0.5,
    )
))

# --- LAYER 2: Glowing dots on top 10 countries ---
dot_lats = [v[0] for v in top_coords.values()]
dot_lons = [v[1] for v in top_coords.values()]
dot_names = list(top_coords.keys())

# Outer glow ring
fig.add_trace(go.Scattergeo(
    lat=dot_lats, lon=dot_lons,
    mode='markers',
    marker=dict(
        size=18, color='rgba(0,180,216,0.15)',
        line=dict(width=1.5, color='rgba(0,180,216,0.5)')
    ),
    hoverinfo='skip', showlegend=False
))

# Inner bright dot — customdata carries country name for JS click handler
fig.add_trace(go.Scattergeo(
    lat=dot_lats, lon=dot_lons,
    mode='markers+text',
    marker=dict(
        size=10, color='#00B4D8',
        line=dict(width=2, color='#90E0EF'),
        symbol='circle'
    ),
    text=dot_names,
    customdata=dot_names,
    textposition='top center',
    textfont=dict(color='#FFFFFF', size=10, family='Segoe UI'),
    hovertemplate='<b>%{customdata}</b><br>Click for details<extra></extra>',
    showlegend=False,
    name='dot'
))

# --- LAYER 3: Arc lines from Asia hub (China) to other top countries ---
china_lat, china_lon = top_coords['China']
arc_colors_cyan   = ['India', 'Japan', 'Bangladesh', 'Vietnam', 'Pakistan', 'Indonesia']
arc_colors_orange = ['United States', 'Brazil', 'Mexico']

def add_arc(fig, lat1, lon1, lat2, lon2, color, width=1.5):
    # Bezier-like arc using intermediate points
    import numpy as np
    n = 50
    t = [i/n for i in range(n+1)]
    # midpoint with altitude
    mid_lat = (lat1 + lat2) / 2
    mid_lon = (lon1 + lon2) / 2
    # offset mid upward proportional to distance
    dist = ((lat2-lat1)**2 + (lon2-lon1)**2)**0.5
    offset = dist * 0.3
    ctrl_lat = mid_lat + offset
    ctrl_lon = mid_lon

    lats = [lat1*(1-ti)**2 + ctrl_lat*2*ti*(1-ti) + lat2*ti**2 for ti in t]
    lons = [lon1*(1-ti)**2 + ctrl_lon*2*ti*(1-ti) + lon2*ti**2 for ti in t]

    fig.add_trace(go.Scattergeo(
        lat=lats, lon=lons,
        mode='lines',
        line=dict(width=width, color=color),
        hoverinfo='skip', showlegend=False,
        opacity=0.7
    ))

for name in arc_colors_cyan:
    if name in top_coords and name != 'China':
        lat2, lon2 = top_coords[name]
        add_arc(fig, china_lat, china_lon, lat2, lon2, 'rgba(0,180,216,0.8)')

for name in arc_colors_orange:
    if name in top_coords:
        lat2, lon2 = top_coords[name]
        add_arc(fig, china_lat, china_lon, lat2, lon2, 'rgba(255,140,50,0.8)')

# --- REGION LABELS ---
region_labels = [
    dict(lat=54, lon=-100, text='North America'),
    dict(lat=54, lon=15,   text='Europe'),
    dict(lat=10, lon=20,   text='Africa'),
    dict(lat=30, lon=85,   text='Asia'),
    dict(lat=-25, lon=135, text='Australia'),
    dict(lat=-15, lon=-55, text='South America'),
]

fig.add_trace(go.Scattergeo(
    lat=[r['lat'] for r in region_labels],
    lon=[r['lon'] for r in region_labels],
    mode='text',
    text=[r['text'] for r in region_labels],
    textfont=dict(color='rgba(144,224,239,0.5)', size=13, family='Segoe UI'),
    hoverinfo='skip', showlegend=False
))

# --- HIGHLIGHT TRACES (empty at start, filled by JS) ---
# Gold choropleth border on selected country
fig.add_trace(go.Choropleth(
    locations=[], z=[],
    colorscale=[[0,'#FFD700'],[1,'#FFD700']],
    showscale=False,
    marker_line_color='#FFD700',
    marker_line_width=3,
    name='highlight',
    hoverinfo='skip'
))

# Gold glow dot on selected country (initially hidden)
fig.add_trace(go.Scattergeo(
    lat=[0], lon=[0],
    mode='markers',
    marker=dict(
        size=24, color='rgba(255,215,0,0.2)',
        line=dict(width=2.5, color='#FFD700'),
        symbol='circle'
    ),
    visible=False,
    name='highlight_dot',
    hoverinfo='skip',
    showlegend=False
))

# --- LAYOUT ---
fig.update_layout(
    geo=dict(
        showframe=False,
        showcoastlines=True,
        coastlinecolor='rgba(0,180,216,0.35)',
        coastlinewidth=0.6,
        showland=True,
        landcolor='#0D1B2A',
        showocean=True,
        oceancolor='#060D18',
        showlakes=False,
        showcountries=True,
        countrycolor='rgba(0,180,216,0.2)',
        countrywidth=0.3,
        projection_type='natural earth',
        bgcolor='#060D18',
        lonaxis=dict(range=[-180, 180]),
        lataxis=dict(range=[-60, 85]),
    ),
    paper_bgcolor='#060D18',
    plot_bgcolor='#060D18',
    margin=dict(l=0, r=0, t=0, b=0),
    height=500,
    dragmode='pan',
)

fig.write_html('Project/outputs/world_map.html',
               config={'scrollZoom': True, 'displayModeBar': False})
print('Saved: Project/outputs/world_map.html')

# Also save as JSON for inline dashboard embedding
import plotly.io as pio
fig_json = pio.to_json(fig)
with open('Project/outputs/map_data.json','w') as f:
    f.write(fig_json)
print('Saved: Project/outputs/map_data.json')
