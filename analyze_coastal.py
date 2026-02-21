import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import plotly.express as px
import numpy as np

# Load data
df = pd.read_csv('countries.csv')

# Clean data - remove rows with missing coastal status
df_clean = df[df['is_coastal_guess'].notna()].copy()

# Convert is_coastal_guess to boolean for better labeling
df_clean['is_coastal'] = df_clean['is_coastal_guess'].astype(bool)
df_clean['coastal_label'] = df_clean['is_coastal'].map({True: 'Coastal', False: 'Inland'})

# Remove rows with missing key metrics
df_pop = df_clean[df_clean['population'].notna()].copy()
df_gdp = df_clean[df_clean['gdp'].notna()].copy()
df_gdp_per_capita = df_clean[df_clean['gdp_per_capita'].notna()].copy()
df_hdi = df_clean[df_clean['hdi'].notna()].copy()
df_distance = df_clean[df_clean['distance_from_coastline'].notna()].copy()
df_polity = df_clean[df_clean['polity_score'].notna()].copy()
df_cpi = df_clean[df_clean['cpi_score'].notna()].copy()

# Color scheme
colors = {'Coastal': '#3498db', 'Inland': '#e74c3c'}

# Create subplots
fig = make_subplots(
    rows=4, cols=2,
    subplot_titles=('Population Distribution by Coastal Status',
                   'GDP Distribution by Coastal Status',
                   'GDP per Capita by Coastal Status',
                   'HDI by Coastal Status',
                   'Polity Score (Democracy) by Coastal Status',
                   'Corruption Perceptions Index by Coastal Status',
                   'Distribution of Coastal vs Inland Capitals',
                   'Distance from Coast for Inland Capitals'),
    specs=[[{"type": "box"}, {"type": "box"}],
           [{"type": "violin"}, {"type": "violin"}],
           [{"type": "violin"}, {"type": "violin"}],
           [{"type": "bar"}, {"type": "histogram"}]],
    vertical_spacing=0.08,
    horizontal_spacing=0.1
)

# 1. Population box plot (log scale)
for label in ['Coastal', 'Inland']:
    data = df_pop[df_pop['coastal_label'] == label]['population']
    fig.add_trace(
        go.Box(y=data, name=label, marker_color=colors[label],
               hovertemplate='%{y:,.0f}<extra></extra>',
               showlegend=False),
        row=1, col=1
    )
fig.update_yaxes(type="log", title_text="Population (log scale)", row=1, col=1)

# 2. GDP box plot (log scale)
for label in ['Coastal', 'Inland']:
    data = df_gdp[df_gdp['coastal_label'] == label]['gdp']
    fig.add_trace(
        go.Box(y=data, name=label, marker_color=colors[label],
               hovertemplate='$%{y:,.0f}<extra></extra>',
               showlegend=False),
        row=1, col=2
    )
fig.update_yaxes(type="log", title_text="GDP (log scale)", row=1, col=2)

# 3. GDP per capita violin plot
for label in ['Coastal', 'Inland']:
    data = df_gdp_per_capita[df_gdp_per_capita['coastal_label'] == label]
    fig.add_trace(
        go.Violin(y=data['gdp_per_capita'], name=label,
                 marker_color=colors[label],
                 box_visible=True, meanline_visible=True,
                 hovertemplate='%{y:,.2f}<extra></extra>',
                 showlegend=False,
                 x0=label),
        row=2, col=1
    )
fig.update_yaxes(title_text="GDP per Capita ($)", row=2, col=1)

# 4. HDI violin plot
for label in ['Coastal', 'Inland']:
    data = df_hdi[df_hdi['coastal_label'] == label]
    fig.add_trace(
        go.Violin(y=data['hdi'], name=label,
                 marker_color=colors[label],
                 box_visible=True, meanline_visible=True,
                 hovertemplate='%{y:.3f}<extra></extra>',
                 showlegend=False,
                 x0=label),
        row=2, col=2
    )
fig.update_yaxes(title_text="Human Development Index", row=2, col=2)

# 5. Polity Score violin plot
for label in ['Coastal', 'Inland']:
    data = df_polity[df_polity['coastal_label'] == label]
    fig.add_trace(
        go.Violin(y=data['polity_score'], name=label,
                 marker_color=colors[label],
                 box_visible=True, meanline_visible=True,
                 hovertemplate='%{y:.1f}<extra></extra>',
                 showlegend=False,
                 x0=label),
        row=3, col=1
    )
fig.update_yaxes(title_text="Polity Score (-10 to +10)", row=3, col=1)

# 6. CPI Score violin plot
for label in ['Coastal', 'Inland']:
    data = df_cpi[df_cpi['coastal_label'] == label]
    fig.add_trace(
        go.Violin(y=data['cpi_score'], name=label,
                 marker_color=colors[label],
                 box_visible=True, meanline_visible=True,
                 hovertemplate='%{y:.1f}<extra></extra>',
                 showlegend=False,
                 x0=label),
        row=3, col=2
    )
fig.update_yaxes(title_text="CPI Score (0-100)", row=3, col=2)

# 7. Count bar chart
coastal_counts = df_clean['coastal_label'].value_counts()
fig.add_trace(
    go.Bar(x=coastal_counts.index, y=coastal_counts.values,
           marker_color=[colors[label] for label in coastal_counts.index],
           text=coastal_counts.values,
           textposition='outside',
           hovertemplate='%{x}: %{y} countries<extra></extra>',
           showlegend=False),
    row=4, col=1
)
fig.update_yaxes(title_text="Number of Countries", row=4, col=1)

# 8. Distance histogram for inland capitals
inland_distances = df_distance[df_distance['is_coastal'] == False]['distance_from_coastline']
fig.add_trace(
    go.Histogram(x=inland_distances,
                marker_color=colors['Inland'],
                nbinsx=30,
                hovertemplate='Distance: %{x:.0f} km<br>Count: %{y}<extra></extra>',
                showlegend=False),
    row=4, col=2
)
fig.update_xaxes(title_text="Distance from Coastline (km)", row=4, col=2)
fig.update_yaxes(title_text="Number of Countries", row=4, col=2)

# Update layout
fig.update_layout(
    title_text="<b>Impact of Coastal Capital Location on Country Metrics</b>",
    title_font_size=20,
    height=1600,
    showlegend=False,
    hovermode='closest'
)

# Save as HTML
fig.write_html('coastal_analysis_dashboard.html')
print("✓ Interactive dashboard saved as 'coastal_analysis_dashboard.html'")

# Print summary statistics
print("\n" + "="*70)
print("SUMMARY STATISTICS: COASTAL vs INLAND CAPITALS")
print("="*70)

print(f"\n{'DISTRIBUTION:':<40}")
print(f"  Coastal capitals: {coastal_counts.get('Coastal', 0)} countries ({coastal_counts.get('Coastal', 0)/len(df_clean)*100:.1f}%)")
print(f"  Inland capitals:  {coastal_counts.get('Inland', 0)} countries ({coastal_counts.get('Inland', 0)/len(df_clean)*100:.1f}%)")

print(f"\n{'POPULATION (median):':<40}")
coastal_pop = df_pop[df_pop['is_coastal'] == True]['population'].median()
inland_pop = df_pop[df_pop['is_coastal'] == False]['population'].median()
print(f"  Coastal: {coastal_pop:,.0f}")
print(f"  Inland:  {inland_pop:,.0f}")
print(f"  Difference: {((coastal_pop - inland_pop) / inland_pop * 100):+.1f}%")

print(f"\n{'GDP (median):':<40}")
coastal_gdp = df_gdp[df_gdp['is_coastal'] == True]['gdp'].median()
inland_gdp = df_gdp[df_gdp['is_coastal'] == False]['gdp'].median()
print(f"  Coastal: ${coastal_gdp:,.0f}")
print(f"  Inland:  ${inland_gdp:,.0f}")
print(f"  Difference: {((coastal_gdp - inland_gdp) / inland_gdp * 100):+.1f}%")

print(f"\n{'GDP PER CAPITA (median):':<40}")
coastal_gdp_pc = df_gdp_per_capita[df_gdp_per_capita['is_coastal'] == True]['gdp_per_capita'].median()
inland_gdp_pc = df_gdp_per_capita[df_gdp_per_capita['is_coastal'] == False]['gdp_per_capita'].median()
print(f"  Coastal: ${coastal_gdp_pc:,.2f}")
print(f"  Inland:  ${inland_gdp_pc:,.2f}")
print(f"  Difference: {((coastal_gdp_pc - inland_gdp_pc) / inland_gdp_pc * 100):+.1f}%")

print(f"\n{'HDI (mean):':<40}")
coastal_hdi = df_hdi[df_hdi['is_coastal'] == True]['hdi'].mean()
inland_hdi = df_hdi[df_hdi['is_coastal'] == False]['hdi'].mean()
print(f"  Coastal: {coastal_hdi:.3f}")
print(f"  Inland:  {inland_hdi:.3f}")
print(f"  Difference: {((coastal_hdi - inland_hdi) / inland_hdi * 100):+.1f}%")

print(f"\n{'POLITY SCORE (mean):':<40}")
coastal_polity = df_polity[df_polity['is_coastal'] == True]['polity_score'].mean()
inland_polity = df_polity[df_polity['is_coastal'] == False]['polity_score'].mean()
print(f"  Coastal: {coastal_polity:.2f}")
print(f"  Inland:  {inland_polity:.2f}")
print(f"  Difference: {(coastal_polity - inland_polity):+.2f} points")
print(f"  Note: -10 (autocracy) to +10 (democracy)")

print(f"\n{'CORRUPTION PERCEPTIONS INDEX (mean):':<40}")
coastal_cpi = df_cpi[df_cpi['is_coastal'] == True]['cpi_score'].mean()
inland_cpi = df_cpi[df_cpi['is_coastal'] == False]['cpi_score'].mean()
print(f"  Coastal: {coastal_cpi:.2f}")
print(f"  Inland:  {inland_cpi:.2f}")
print(f"  Difference: {(coastal_cpi - inland_cpi):+.2f} points")
print(f"  Note: 0 (highly corrupt) to 100 (very clean)")

print(f"\n{'INLAND CAPITALS:':<40}")
print(f"  Average distance from coast: {inland_distances.mean():.1f} km")
print(f"  Median distance from coast: {inland_distances.median():.1f} km")
print(f"  Furthest from coast: {inland_distances.max():.1f} km ({df_distance[df_distance['distance_from_coastline'] == inland_distances.max()]['country name'].values[0]})")

print("\n" + "="*70)

# Additional analysis: By continent
print("\n{'COASTAL vs INLAND BY CONTINENT:':<40}")
print("="*70)
continent_analysis = df_clean.groupby(['continent', 'coastal_label']).size().unstack(fill_value=0)
continent_analysis['Total'] = continent_analysis.sum(axis=1)
continent_analysis['% Coastal'] = (continent_analysis.get('Coastal', 0) / continent_analysis['Total'] * 100).round(1)
print(continent_analysis[['Coastal', 'Inland', 'Total', '% Coastal']].to_string())

print("\n" + "="*70)
