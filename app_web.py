import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np
from datetime import datetime
from app_data import get_or_create_data

# --- Configuration de la page ---
st.set_page_config(
    page_title="SmartSpend AI | Ultimate Edition", 
    layout="wide", 
    page_icon="💎",
    initial_sidebar_state="expanded"
)

# --- CSS Ultra Moderne avec Animations ---
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700;800&display=swap');
    
    * {
        font-family: 'Inter', sans-serif;
    }
    
    .main {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
    }
    
    .stMetric {
        background: rgba(255, 255, 255, 0.95);
        backdrop-filter: blur(10px);
        padding: 25px;
        border-radius: 20px;
        box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.37);
        border: 1px solid rgba(255, 255, 255, 0.18);
        transition: all 0.3s ease;
        animation: fadeInUp 0.6s ease;
    }
    
    .stMetric:hover {
        transform: translateY(-10px);
        box-shadow: 0 12px 48px 0 rgba(31, 38, 135, 0.5);
    }
    
    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    body, .stMarkdown, p {
        color: #222 !important;
    }
    
    .stMarkdown h2, .stMarkdown h3 {
        color: #1a1a1a !important;
    }
    
    .stMetric > div > div:first-child {
        font-size: 0.9rem;
        color: #333;
        text-transform: uppercase;
        letter-spacing: 2px;
        font-weight: 700;
    }
    
    .stMetric > div > div:nth-child(2) {
        font-size: 2.8rem;
        font-weight: 800;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    
    h1 {
        font-size: 3.5rem;
        font-weight: 800;
        color: #1a1a1a;
        text-align: center;
        margin-bottom: 0;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
    }
    
    @keyframes titleGlow {
        0%, 100% { text-shadow: 0 0 20px rgba(255, 255, 255, 0.5); }
        50% { text-shadow: 0 0 40px rgba(255, 255, 255, 0.8); }
    }
    
    .subtitle {
        text-align: center;
        color: rgba(255, 255, 255, 0.9);
        font-size: 1.2rem;
        margin-top: 10px;
        font-weight: 300;
        letter-spacing: 1px;
    }
    
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background: rgba(255, 255, 255, 0.9);
        backdrop-filter: blur(10px);
        border-radius: 15px;
        padding: 8px;
    }
    
    .stTabs [data-baseweb="tab"] {
        background: rgba(200, 200, 200, 0.4);
        border-radius: 10px;
        color: #333;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        transform: scale(1.05);
    }
    
    .stExpander {
        background: rgba(255, 255, 255, 0.95);
        border-radius: 15px;
        border: none;
        box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.37);
    }
    
    .glass-card {
        background: rgba(255, 255, 255, 0.95);
        backdrop-filter: blur(10px);
        border-radius: 20px;
        padding: 30px;
        box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.37);
        border: 1px solid rgba(255, 255, 255, 0.18);
        margin: 20px 0;
    }
    
    .sidebar .sidebar-content {
        background: linear-gradient(180deg, #f5f7fa 0%, #e8ecf1 100%);
        backdrop-filter: blur(10px);
    }
    
    .stButton > button {
        background: linear-gradient(135deg, #4a90e2 0%, #357abd 100%);
        color: white;
        border: none;
        border-radius: 25px;
        padding: 12px 30px;
        font-weight: 600;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px 0 rgba(74, 144, 226, 0.5);
    }
    
    .stButton > button:hover {
        transform: translateY(-3px);
        box-shadow: 0 6px 20px 0 rgba(74, 144, 226, 0.8);
    }
    
    /* Animation pour les graphiques */
    .js-plotly-plot {
        animation: fadeIn 0.8s ease;
    }
    
    @keyframes fadeIn {
        from { opacity: 0; }
        to { opacity: 1; }
    }
    
    /* Streamlit main container background */
    [data-testid="stAppViewContainer"] {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%) !important;
    }
    
    [data-testid="stSidebarNav"] {
        background: linear-gradient(180deg, #f5f7fa 0%, #e8ecf1 100%) !important;
    }
    </style>
    """, unsafe_allow_html=True)

# --- Récupération des données ---
df_raw = get_or_create_data()

# --- Sidebar Ultra Moderne ---
with st.sidebar:
    st.markdown("<h1 style='text-align: center; color: white; font-size: 2rem;'>⚙️ CONTRÔLE</h1>", unsafe_allow_html=True)
    st.markdown("---")
    
    # Filtre temporel avec style
    st.markdown("<p style='color: white; font-weight: 600;'>📅 PÉRIODE D'ANALYSE</p>", unsafe_allow_html=True)
    
    # Date picker pour mois
    periods = pd.to_datetime(df_raw['date']).dt.to_period('M').unique()
    sorted_periods = sorted(periods, reverse=True)
    selected_month = st.selectbox(
        "Filtrer par mois",
        options=sorted_periods,
        format_func=lambda x: x.strftime('%B %Y')
    )
    
    # Filtre par catégorie
    st.markdown("<p style='color: white; font-weight: 600; margin-top: 20px;'>🏷️ CATÉGORIES</p>", unsafe_allow_html=True)
    categories = ['Toutes'] + sorted(df_raw['categorie'].unique().tolist())
    selected_category = st.selectbox("Sélectionner une catégorie", categories)
    
    st.markdown("---")
    st.markdown("<p style='color: white; font-size: 0.8rem; text-align: center;'>💎 SmartSpend AI Ultimate<br>Développé par Lancine Keita<br>© 2025</p>", unsafe_allow_html=True)

# --- Application des filtres ---
df = df_raw[pd.to_datetime(df_raw['date']).dt.to_period('M') == selected_month].copy()
if selected_category != 'Toutes':
    df = df[df['categorie'] == selected_category]

if df.empty:
    st.warning("⚠️ Aucune donnée pour cette période")
    st.stop()

# --- En-tête Principal avec Animation ---
st.markdown("<h1>⚖️ SmartSpend AI : Financial Intelligence</h1>", unsafe_allow_html=True)
st.markdown(f"<p class='subtitle'>Plateforme d'analyse prédictive pour la gestion de patrimoine</p>", unsafe_allow_html=True)
st.markdown("---")

# --- KPI Cards Ultra Modernes ---
col1, col2, col3, col4 = st.columns(4)

solde = df['montant'].sum()
revenus = df[df['montant'] > 0]['montant'].sum()
depenses = df[df['montant'] < 0]['montant'].sum()
taux_epargne = (solde / revenus) * 100 if revenus > 0 else 0
nb_trans = len(df)

with col1:
    st.metric("💰 Solde Net", f"{solde:,.2f} €", f"{nb_trans} Trans.")
with col2:
    st.metric("� Total Revenus", f"{revenus:,.2f} €")
with col3:
    st.metric("📉 Total Dépenses", f"{depenses:,.2f} €")
with col4:
    st.metric("🎯 Taux d'Épargne", f"{taux_epargne:.1f} %")

st.markdown("<br>", unsafe_allow_html=True)

# --- Onglets avec Graphiques 3D ---
tab1, tab2, tab3, tab4 = st.tabs(["📊 Évolution Temporelle", "🎯 Répartition", "� Analyse 3D", "🤖 Prédictions"])

with tab1:
    st.markdown("### � Tendance des Flux Financiers")
    
    # Graphique en ligne 3D avec animation
    df_daily = df.groupby('date')['montant'].sum().reset_index()
    df_daily['cumul'] = df_daily['montant'].cumsum()
    
    fig_3d_line = go.Figure()
    
    # Ligne principale 3D
    fig_3d_line.add_trace(go.Scatter3d(
        x=df_daily['date'],
        y=df_daily['montant'],
        z=df_daily['cumul'],
        mode='lines+markers',
        name='Flux',
        line=dict(
            color=df_daily['cumul'],
            colorscale='Viridis',
            width=6
        ),
        marker=dict(
            size=8,
            color=df_daily['cumul'],
            colorscale='Viridis',
            showscale=True,
            colorbar=dict(title="Cumul €")
        )
    ))
    
    fig_3d_line.update_layout(
        scene=dict(
            xaxis_title='Date',
            yaxis_title='Montant (€)',
            zaxis_title='Cumul (€)',
            camera=dict(
                eye=dict(x=1.5, y=1.5, z=1.3)
            ),
            bgcolor='rgba(240, 240, 255, 0.9)'
        ),
        title='Évolution 3D des Flux Financiers',
        height=600,
        paper_bgcolor='rgba(255, 255, 255, 0.95)',
        font=dict(size=12)
    )
    
    st.plotly_chart(fig_3d_line, use_container_width=True)

with tab2:
    col_left, col_right = st.columns(2)
    
    with col_left:
        st.markdown("#### 🥧 Répartition des Dépenses")
        
        # Donut chart interactif et visible
        dep_df = df[df['montant'] < 0].groupby('categorie')['montant'].sum().abs().reset_index()
        dep_df.columns = ['categorie', 'montant_abs']
        
        fig_donut = go.Figure(data=[go.Pie(
            labels=dep_df['categorie'],
            values=dep_df['montant_abs'],
            hole=.5,
            marker=dict(
                colors=px.colors.qualitative.Bold,
                line=dict(color='white', width=3)
            ),
            textfont=dict(size=16, color='white'),
            textposition='inside',
            textinfo='label+percent',
            hovertemplate='<b>%{label}</b><br>Montant: %{value:,.2f}€<br>Pourcentage: %{percent}<extra></extra>'
        )])
        
        fig_donut.update_layout(
            height=500,
            paper_bgcolor='rgba(255, 255, 255, 0.95)',
            showlegend=True,
            legend=dict(
                font=dict(size=14),
                bgcolor='rgba(255, 255, 255, 0.8)'
            ),
            title=dict(
                text='Répartition des Dépenses par Catégorie',
                font=dict(size=18, color='#333')
            )
        )
        
        st.plotly_chart(fig_donut, use_container_width=True)
    
    with col_right:
        st.markdown("#### 📊 Top Catégories")
        
        # Graphique en barres 3D avec meilleure visibilité
        cat_summary = df[df['montant'] < 0].groupby('categorie')['montant'].sum().abs().sort_values(ascending=False).head(6)
        
        fig_3d_bars = go.Figure(data=[go.Bar(
            x=cat_summary.index,
            y=cat_summary.values,
            marker=dict(
                color=cat_summary.values,
                colorscale='Plasma',
                line=dict(color='rgba(50, 50, 50, 0.8)', width=2),
                colorbar=dict(title="Montant (€)")
            ),
            text=[f"<b>{v:,.0f}€</b>" for v in cat_summary.values],
            textposition='outside',
            textfont=dict(size=14, color='#333'),
            hovertemplate='<b>%{x}</b><br>Montant: %{y:,.2f}€<extra></extra>'
        )])
        
        fig_3d_bars.update_layout(
            title=dict(
                text='Top 6 Catégories de Dépenses',
                font=dict(size=18, color='#333')
            ),
            xaxis=dict(
                title='Catégorie',
                title_font=dict(size=14, color='#333'),
                tickfont=dict(size=12, color='#333')
            ),
            yaxis=dict(
                title='Montant (€)',
                title_font=dict(size=14, color='#333'),
                tickfont=dict(size=12, color='#333')
            ),
            height=500,
            paper_bgcolor='rgba(255, 255, 255, 0.95)',
            plot_bgcolor='rgba(240, 240, 255, 0.5)'
        )
        
        st.plotly_chart(fig_3d_bars, use_container_width=True)

with tab3:
    st.markdown("### 🔮 Visualisation 3D Avancée")
    
    # Surface 3D avec heatmap temporelle - VERSION AMÉLIORÉE
    df_pivot = df.copy()
    df_pivot['jour'] = pd.to_datetime(df_pivot['date']).dt.day
    df_pivot['type_num'] = df_pivot['type'].map({'Revenu': 1, 'Dépense': -1})
    
    # Créer une grille 3D avec meilleure visibilité
    x = df_pivot['jour'].values
    y = df_pivot['type_num'].values
    z = df_pivot['montant'].abs().values
    
    # Texte pour hover
    hover_text = [f"<b>{row['categorie']}</b><br>{row['montant']:.2f}€<br>Date: {row['date']}" 
                  for _, row in df_pivot.iterrows()]
    
    fig_3d_surface = go.Figure(data=[go.Scatter3d(
        x=x,
        y=y,
        z=z,
        mode='markers',
        marker=dict(
            size=12,
            color=z,
            colorscale='Turbo',
            showscale=True,
            colorbar=dict(
                title=dict(text="Montant (€)", font=dict(size=14, color='white')),
                tickfont=dict(size=12, color='white'),
                bgcolor='rgba(0, 0, 0, 0.5)'
            ),
            line=dict(color='rgba(255, 255, 255, 0.8)', width=1),
            opacity=0.9
        ),
        text=hover_text,
        hovertemplate='%{text}<extra></extra>'
    )])
    
    fig_3d_surface.update_layout(
        scene=dict(
            xaxis=dict(
                title=dict(text='Jour du Mois', font=dict(size=14, color='white')),
                tickfont=dict(size=12, color='white'),
                gridcolor='rgba(255, 255, 255, 0.3)',
                backgroundcolor='rgba(20, 20, 50, 0.8)'
            ),
            yaxis=dict(
                title=dict(text='Type de Transaction', font=dict(size=14, color='white')),
                tickvals=[-1, 1],
                ticktext=['Dépense', 'Revenu'],
                tickfont=dict(size=12, color='white'),
                gridcolor='rgba(255, 255, 255, 0.3)',
                backgroundcolor='rgba(20, 20, 50, 0.8)'
            ),
            zaxis=dict(
                title=dict(text='Montant (€)', font=dict(size=14, color='white')),
                tickfont=dict(size=12, color='white'),
                gridcolor='rgba(255, 255, 255, 0.3)',
                backgroundcolor='rgba(20, 20, 50, 0.8)'
            ),
            camera=dict(
                eye=dict(x=1.8, y=1.8, z=1.3)
            ),
            bgcolor='rgba(10, 10, 40, 0.95)'
        ),
        title=dict(
            text='<b>Carte 3D des Transactions</b>',
            font=dict(size=20, color='#333')
        ),
        height=700,
        paper_bgcolor='rgba(255, 255, 255, 0.95)'
    )
    
    st.plotly_chart(fig_3d_surface, use_container_width=True)
    
    # Animation de particules (simulation) - VERSION VISIBLE
    st.markdown("#### ✨ Flux de Trésorerie Animé")
    
    # Créer un graphique animé avec meilleure visibilité
    frames_data = []
    for i in range(1, len(df_daily) + 1):
        frames_data.append(df_daily.iloc[:i])
    
    fig_animated = go.Figure(
        data=[go.Scatter(
            x=df_daily['date'][:1],
            y=df_daily['cumul'][:1],
            mode='lines+markers',
            line=dict(color='#667eea', width=4),
            marker=dict(size=12, color='#764ba2', line=dict(color='white', width=2)),
            fill='tozeroy',
            fillcolor='rgba(102, 126, 234, 0.3)'
        )],
        layout=go.Layout(
            title=dict(text="<b>Animation du Cumul Financier</b>", font=dict(size=18, color='#333')),
            xaxis=dict(
                range=[df_daily['date'].min(), df_daily['date'].max()],
                title='Date',
                title_font=dict(size=14, color='#333'),
                tickfont=dict(size=12, color='#333'),
                gridcolor='rgba(200, 200, 200, 0.3)'
            ),
            yaxis=dict(
                range=[df_daily['cumul'].min() - 100, df_daily['cumul'].max() + 100],
                title='Cumul (€)',
                title_font=dict(size=14, color='#333'),
                tickfont=dict(size=12, color='#333'),
                gridcolor='rgba(200, 200, 200, 0.3)'
            ),
            paper_bgcolor='rgba(255, 255, 255, 0.95)',
            plot_bgcolor='rgba(240, 240, 255, 0.3)',
            updatemenus=[dict(
                type="buttons",
                buttons=[dict(
                    label="▶ Play Animation", 
                    method="animate", 
                    args=[None, {"frame": {"duration": 150, "redraw": True}, "fromcurrent": True}]
                )],
                x=0.1,
                y=1.15
            )]
        ),
        frames=[go.Frame(
            data=[go.Scatter(
                x=frame['date'],
                y=frame['cumul'],
                mode='lines+markers',
                line=dict(color='#667eea', width=4),
                marker=dict(size=12, color='#764ba2', line=dict(color='white', width=2)),
                fill='tozeroy',
                fillcolor='rgba(102, 126, 234, 0.3)'
            )]
        ) for frame in frames_data]
    )
    
    fig_animated.update_layout(height=450, paper_bgcolor='rgba(255, 255, 255, 0.95)')
    st.plotly_chart(fig_animated, use_container_width=True)

with tab4:
    st.markdown("### 🤖 Prédictions & Insights IA")
    
    col_pred1, col_pred2 = st.columns(2)
    
    with col_pred1:
        # Gauge ultra moderne
        avg_daily_expense = abs(df[df['montant'] < 0]['montant'].sum() / df['date'].nunique())
        days_remaining = 30 - datetime.now().day
        projected_expense = avg_daily_expense * days_remaining
        budget_limit = 2000
        
        fig_gauge = go.Figure(go.Indicator(
            mode="gauge+number+delta",
            value=abs(depenses),
            domain={'x': [0, 1], 'y': [0, 1]},
            title={'text': "Dépenses du Mois", 'font': {'size': 24}},
            delta={'reference': budget_limit, 'increasing': {'color': "red"}},
            gauge={
                'axis': {'range': [None, budget_limit * 1.5]},
                'bar': {'color': "darkblue", 'thickness': 0.75},
                'bgcolor': "white",
                'borderwidth': 2,
                'bordercolor': "gray",
                'steps': [
                    {'range': [0, budget_limit * 0.6], 'color': 'lightgreen'},
                    {'range': [budget_limit * 0.6, budget_limit], 'color': 'yellow'},
                    {'range': [budget_limit, budget_limit * 1.5], 'color': 'red'}
                ],
                'threshold': {
                    'line': {'color': "red", 'width': 4},
                    'thickness': 0.75,
                    'value': budget_limit
                }
            }
        ))
        
        fig_gauge.update_layout(
            height=400,
            paper_bgcolor='rgba(255, 255, 255, 0.95)',
            font={'size': 16}
        )
        
        st.plotly_chart(fig_gauge, use_container_width=True)
        
        if abs(depenses) + projected_expense > budget_limit:
            st.error(f"⚠️ Projection : Dépassement de {(abs(depenses) + projected_expense - budget_limit):,.2f}€ en fin de mois!")
        else:
            st.success(f"✅ Projection : Budget OK! Marge de {(budget_limit - abs(depenses) - projected_expense):,.2f}€")
    
    with col_pred2:
        # Radar chart des catégories
        cat_amounts = df[df['montant'] < 0].groupby('categorie')['montant'].sum().abs()
        
        fig_radar = go.Figure(data=go.Scatterpolar(
            r=cat_amounts.values,
            theta=cat_amounts.index,
            fill='toself',
            fillcolor='rgba(102, 126, 234, 0.5)',
            line=dict(color='rgb(102, 126, 234)', width=3),
            marker=dict(size=10, color='rgb(118, 75, 162)')
        ))
        
        fig_radar.update_layout(
            polar=dict(
                radialaxis=dict(
                    visible=True,
                    range=[0, cat_amounts.max() * 1.2]
                ),
                bgcolor='rgba(240, 240, 255, 0.5)'
            ),
            showlegend=False,
            title="Profil de Dépenses",
            height=400,
            paper_bgcolor='rgba(255, 255, 255, 0.95)'
        )
        
        st.plotly_chart(fig_radar, use_container_width=True)
    
    # Insights IA
    st.markdown("#### 💡 Insights Générés par IA")
    
    insights_col1, insights_col2, insights_col3 = st.columns(3)
    
    with insights_col1:
        st.info(f"💡 **Catégorie dominante**\n\n{df[df['montant'] < 0].groupby('categorie')['montant'].sum().abs().idxmax()}")
    
    with insights_col2:
        st.success(f"📊 **Transaction moyenne**\n\n{df['montant'].abs().mean():,.2f}€")
    
    with insights_col3:
        st.warning(f"📅 **Jours d'activité**\n\n{df['date'].nunique()} jours")

# --- Tableau de Données Premium ---
st.markdown("<br>", unsafe_allow_html=True)

with st.expander("🔍 **Voir le détail des transactions**"):
    st.dataframe(
        df.style.background_gradient(subset=['montant'], cmap='RdYlGn'),
        use_container_width=True,
        height=400
    )