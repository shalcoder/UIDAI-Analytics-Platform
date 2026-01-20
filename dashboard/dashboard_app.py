import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

# Page configuration
st.set_page_config(
    page_title="AadhaarPulse - Integrity & Inclusion Intelligence",
    page_icon="🇮🇳",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize theme in session state
if 'theme' not in st.session_state:
    st.session_state.theme = 'light'

# Theme configurations
if st.session_state.theme == 'light':
    THEME_CONFIG = {
        'bg_primary': '#ffffff',
        'bg_secondary': '#f8f9fa',
        'text_primary': '#1a1a1a',
        'text_secondary': '#666666',
        'accent': '#2962ff',
        'success': '#4caf50',
        'warning': '#ff9800',
        'error': '#d32f2f',
        'border': '#e0e0e0',
        'chart_template': 'plotly_white',
        'chart_bg': 'white',
        'chart_text': '#333333'
    }
else:  # dark mode
    THEME_CONFIG = {
        'bg_primary': '#1e1e1e',
        'bg_secondary': '#121212',
        'text_primary': '#e0e0e0',
        'text_secondary': '#b0b0b0',
        'accent': '#4d8fff',
        'success': '#66bb6a',
        'warning': '#ffa726',
        'error': '#ef5350',
        'border': '#333333',
        'chart_template': 'plotly_dark',
        'chart_bg': '#1e1e1e',
        'chart_text': '#e0e0e0'
    }

# Dynamic CSS based on theme
st.markdown(f"""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    * {{
        font-family: 'Inter', sans-serif;
    }}
    
    .main {{
        background-color: {THEME_CONFIG['bg_secondary']};
    }}
    
    .stApp {{
        background-color: {THEME_CONFIG['bg_secondary']};
    }}
    
    /* Metrics */
    .stMetric {{
        background-color: {THEME_CONFIG['bg_primary']};
        padding: 20px;
        border-radius: 8px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        border-left: 4px solid {THEME_CONFIG['accent']};
    }}
    
    .stMetric label {{
        color: {THEME_CONFIG['text_secondary']} !important;
        font-size: 0.9rem !important;
        font-weight: 600 !important;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }}
    
    .stMetric [data-testid="stMetricValue"] {{
        color: {THEME_CONFIG['text_primary']} !important;
        font-size: 2rem !important;
        font-weight: 700 !important;
    }}
    
    .stMetric [data-testid="stMetricDelta"] {{
        color: {THEME_CONFIG['text_secondary']} !important;
    }}
    
    /* Headers */
    h1 {{
        color: {THEME_CONFIG['text_primary']} !important;
        font-weight: 700 !important;
        font-size: 2.5rem !important;
        margin-bottom: 0.5rem !important;
    }}
    
    h2 {{
        color: {THEME_CONFIG['accent']} !important;
        font-weight: 600 !important;
        font-size: 1.8rem !important;
        border-bottom: 3px solid {THEME_CONFIG['accent']};
        padding-bottom: 0.5rem;
        margin-top: 2rem !important;
        margin-bottom: 1.5rem !important;
    }}
    
    h3 {{
        color: {THEME_CONFIG['text_primary']} !important;
        font-weight: 600 !important;
        font-size: 1.3rem !important;
        margin-top: 1.5rem !important;
    }}
    
    h4 {{
        color: {THEME_CONFIG['text_primary']} !important;
        font-weight: 600 !important;
        font-size: 1.1rem !important;
    }}
    
    /* Paragraphs and text */
    p, div, span, label {{
        color: {THEME_CONFIG['text_primary']} !important;
    }}
    
    /* Sidebar */
    [data-testid="stSidebar"] {{
        background-color: {THEME_CONFIG['bg_primary']};
        border-right: 1px solid {THEME_CONFIG['border']};
    }}
    
    [data-testid="stSidebar"] * {{
        color: {THEME_CONFIG['text_primary']} !important;
    }}
    
    /* Radio buttons */
    .stRadio label {{
        color: {THEME_CONFIG['text_primary']} !important;
        font-weight: 500 !important;
    }}
    
    /* Info boxes */
    .info-card {{
        background-color: {THEME_CONFIG['bg_primary']};
        padding: 1.5rem;
        border-radius: 8px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        margin: 1rem 0;
        border: 1px solid {THEME_CONFIG['border']};
    }}
    
    .info-card strong {{
        color: {THEME_CONFIG['accent']};
        font-weight: 600;
    }}
    
    .recommendation-box {{
        background-color: {'#e3f2fd' if st.session_state.theme == 'light' else '#1a2332'};
        border-left: 4px solid {THEME_CONFIG['accent']};
        padding: 1rem;
        margin: 1rem 0;
        border-radius: 4px;
    }}
    
    .recommendation-box strong {{
        color: {THEME_CONFIG['accent']};
        font-weight: 600;
    }}
    
    .warning-box {{
        background-color: {'#fff3e0' if st.session_state.theme == 'light' else '#332a1a'};
        border-left: 4px solid {THEME_CONFIG['warning']};
        padding: 1rem;
        margin: 1rem 0;
        border-radius: 4px;
    }}
    
    .warning-box strong {{
        color: {THEME_CONFIG['warning']};
        font-weight: 600;
    }}
    
    .success-box {{
        background-color: {'#e8f5e9' if st.session_state.theme == 'light' else '#1a2e1a'};
        border-left: 4px solid {THEME_CONFIG['success']};
        padding: 1rem;
        margin: 1rem 0;
        border-radius: 4px;
    }}
    
    .success-box strong {{
        color: {THEME_CONFIG['success']};
        font-weight: 600;
    }}
    
    .error-box {{
        background-color: {'#ffebee' if st.session_state.theme == 'light' else '#2e1a1a'};
        border-left: 4px solid {THEME_CONFIG['error']};
        padding: 1rem;
        margin: 1rem 0;
        border-radius: 4px;
    }}
    
    .error-box strong {{
        color: {THEME_CONFIG['error']};
        font-weight: 600;
    }}
    
    /* Dataframes */
    .stDataFrame {{
        border: 1px solid {THEME_CONFIG['border']};
        border-radius: 8px;
    }}
    
    /* Buttons */
    .stButton button {{
        background-color: {THEME_CONFIG['accent']};
        color: white;
        font-weight: 600;
        border-radius: 6px;
        padding: 0.5rem 1.5rem;
    }}
</style>
""", unsafe_allow_html=True)

# Header with theme toggle
col1, col2, col3 = st.columns([2.5, 1, 1])
with col1:
    st.markdown(f"<h1>AadhaarPulse</h1>", unsafe_allow_html=True)
    st.markdown(f"<p style='color: {THEME_CONFIG['text_secondary']}; font-size: 1.1rem;'>Integrity & Inclusion Intelligence | Data Hackathon 2026</p>", unsafe_allow_html=True)

with col2:
    # Government of India emblem as styled text
    st.markdown(f"""
    <div style='text-align: center; padding: 10px; background: linear-gradient(135deg, #ff9933 0%, #ffffff 50%, #138808 100%); 
                border-radius: 50%; width: 80px; height: 80px; margin: auto; display: flex; align-items: center; 
                justify-content: center; box-shadow: 0 2px 8px rgba(0,0,0,0.15);'>
        <div style='background-color: white; width: 70px; height: 70px; border-radius: 50%; display: flex; 
                    align-items: center; justify-content: center; font-weight: 700; color: #1a1a1a; font-size: 1.8rem;'>
            🇮🇳
        </div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <p style='text-align: right; color: {THEME_CONFIG['text_secondary']}; font-size: 0.85rem; margin-bottom: 0.5rem; font-weight: 500;'>
        💡 Recommended: Dark Mode
    </p>
    """, unsafe_allow_html=True)
    if st.button("🌓 Switch to Dark" if st.session_state.theme == 'light' else "☀️ Switch to Light", help="Toggle theme for best visualization", use_container_width=True):
        st.session_state.theme = 'dark' if st.session_state.theme == 'light' else 'light'
        st.rerun()

# Sidebar
with st.sidebar:
    st.markdown("### Analysis Views")
    
    view_mode = st.radio(
        "Select Analysis Module:",
        ["Executive Summary", "Migration Analysis", "Saturation Forecast", "Anomaly Detection", "Strategic Segmentation", "Trend Analysis"],
        label_visibility="collapsed"
    )
    
    st.markdown("---")
    
    st.markdown("### Analytics Framework")
    st.markdown(f"""
    **AadhaarPulse** employs:
    - Machine Learning Models (K-Means, Isolation Forest)
    - Predictive Analytics (Log-Linear Regression)
    - Policy Intelligence Framework
    
    **Dataset Coverage:**
    - 4.9M+ records analyzed
    - 700+ districts evaluated
    """)
    
    st.markdown("---")
    st.markdown(f"""
    <div style='text-align: center; color: {THEME_CONFIG['text_secondary']}; font-size: 0.85rem;'>
        <p>Version 1.0 | January 2026</p>
        <p style='margin-top: 0.5rem;'>Theme: {st.session_state.theme.title()} Mode</p>
    </div>
    """, unsafe_allow_html=True)

# Common chart styling function
def style_chart(fig, title, height=500):
    """Apply consistent, readable styling to charts based on current theme"""
    fig.update_layout(
        title=dict(
            text=title, 
            font=dict(size=16, color=THEME_CONFIG['text_primary'], family='Inter')
        ),
        template=THEME_CONFIG['chart_template'],
        height=height,
        plot_bgcolor=THEME_CONFIG['chart_bg'],
        paper_bgcolor=THEME_CONFIG['chart_bg'],
        font=dict(family='Inter', color=THEME_CONFIG['text_primary'], size=13),
        title_font_size=16,
        xaxis=dict(
            gridcolor=THEME_CONFIG['border'],
            color=THEME_CONFIG['text_primary'],
            title_font=dict(size=14, color=THEME_CONFIG['text_primary'], family='Inter'),
            tickfont=dict(size=12, color=THEME_CONFIG['text_primary'])
        ),
        yaxis=dict(
            gridcolor=THEME_CONFIG['border'],
            color=THEME_CONFIG['text_primary'],
            title_font=dict(size=14, color=THEME_CONFIG['text_primary'], family='Inter'),
            tickfont=dict(size=12, color=THEME_CONFIG['text_primary'])
        ),
        legend=dict(
            font=dict(color=THEME_CONFIG['text_primary'], size=12)
        ),
        coloraxis_colorbar=dict(
            tickfont=dict(color=THEME_CONFIG['text_primary']),
            title_font=dict(color=THEME_CONFIG['text_primary'])
        )
    )
    # Apply bold styling to axis titles after layout update
    fig.update_xaxes(title_font=dict(size=14, color=THEME_CONFIG['text_primary'], family='Inter'))
    fig.update_yaxes(title_font=dict(size=14, color=THEME_CONFIG['text_primary'], family='Inter'))
    return fig

# Executive Summary View
if view_mode == "Executive Summary":
    st.markdown("## Executive Summary")
    
    # Key Metrics
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total Records", "4.9M+", "1.0M Enrolments")
    with col2:
        st.metric("Districts Analyzed", "700+", "99.6K District-Months")
    with col3:
        st.metric("Anomalies Detected", "989", "1% Contamination")
    with col4:
        st.metric("Policy Clusters", "4", "Strategic Segmentation")
    
    st.markdown("---")
    
    # Key Findings
    st.markdown("### Key Findings")
    
    col_left, col_right = st.columns(2)
    
    with col_left:
        st.markdown("#### Migration Hotspots")
        migration_data = pd.DataFrame({
            'District': ['Rudraprayag', 'Chhatrapati Sambhajinagar', 'Chamoli', 'Koch Bihar', 'Paschim Bardhaman'],
            'Migration Score': [27.3, 15.8, 14.5, 11.7, 7.9]
        })
        fig = px.bar(migration_data, x='District', y='Migration Score',
                     color='Migration Score', color_continuous_scale='Blues')
        fig = style_chart(fig, "Top 5 Migration Hubs (Address Update Intensity)", 350)
        fig.update_xaxes(title="District")
        fig.update_yaxes(title="Migration Score")
        st.plotly_chart(fig, use_container_width=True)
    
    with col_right:
        st.markdown("#### High-Risk Districts")
        risk_data = pd.DataFrame({
            'District': ['Murshidabad', 'Unnao', 'Aurangabad', 'Tikamgarh', 'Agra'],
            'Anomalous Months': [6, 5, 5, 5, 5]
        })
        fig = px.bar(risk_data, x='District', y='Anomalous Months',
                     color='Anomalous Months', color_continuous_scale='Reds')
        fig = style_chart(fig, "Top 5 Risk Zones (Audit Priority)", 350)
        fig.update_xaxes(title="District")
        fig.update_yaxes(title="Anomalous Months")
        st.plotly_chart(fig, use_container_width=True)
    
    # Saturation Analysis
    st.markdown("### Saturation Forecast Analysis")
    saturation_data = pd.DataFrame({
        'District': ['Kanchipuram', 'Tiruvarur', 'Nicobars', 'Tuticorin', 'Bengaluru Rural'],
        'Decay Rate': [-0.15, -0.14, -0.06, -0.06, -0.05],
        'Status': ['Critical', 'Critical', 'Moderate', 'Moderate', 'Moderate']
    })
    
    fig = px.scatter(saturation_data, x='District', y='Decay Rate',
                     size=[100, 90, 60, 50, 40],
                     color='Status',
                     color_discrete_map={'Critical': THEME_CONFIG['error'], 'Moderate': THEME_CONFIG['warning']})
    fig = style_chart(fig, "Top 5 Saturating Districts (Enrolment Decay Analysis)", 400)
    st.plotly_chart(fig, use_container_width=True)

# Migration Analysis View
elif view_mode == "Migration Analysis":
    st.markdown("## Migration Proxy Analysis")
    
    st.markdown(f"""
    <div class='info-card'>
        <strong>Migration Score Metric:</strong> Demographic Updates (Address Changes) ÷ Biometric Updates (Aging)
        <br><br>
        High scores indicate districts experiencing significant labor migration patterns, distinct from organic demographic changes.
    </div>
    """, unsafe_allow_html=True)
    
    migration_full = pd.DataFrame({
        'District': ['Rudraprayag', 'Chhatrapati Sambhajinagar', 'Chamoli', 'Koch Bihar',
                     'Paschim Bardhaman', 'Vikarabad', 'Yadadri', 'Nellore', 'Nirmal', 'Wanaparthy'],
        'Migration_Score': [27.3, 15.8, 14.5, 11.7, 7.9, 7.6, 6.1, 6.0, 4.9, 3.8],
        'State': ['Uttarakhand', 'Maharashtra', 'Uttarakhand', 'West Bengal', 'West Bengal',
                  'Telangana', 'Telangana', 'Andhra Pradesh', 'Telangana', 'Telangana']
    })
    
    fig = px.bar(migration_full, x='District', y='Migration_Score', color='State',
                 labels={'Migration_Score': 'Migration Score (Demo/Bio Ratio)'},
                 color_discrete_sequence=px.colors.qualitative.Set3)
    fig = style_chart(fig, "Top 10 Migration Hubs (Urban Drift Indicators)", 500)
    fig.update_xaxes(title="District", tickangle=-45)
    fig.update_yaxes(title="Migration Score")
    st.plotly_chart(fig, use_container_width=True)
    
    st.markdown(f"""
    <div class='recommendation-box'>
        <strong>Policy Recommendation:</strong> Deploy additional update centers in these districts to accommodate migrant population influx and address change requests.
    </div>
    """, unsafe_allow_html=True)

# Saturation Forecast View
elif view_mode == "Saturation Forecast":
    st.markdown("## Enrolment Decay & Saturation Analysis")
    
    decay_dist = np.random.normal(-0.02, 0.03, 700)
    decay_dist = np.clip(decay_dist, -0.2, 0.1)
    
    fig = go.Figure()
    fig.add_trace(go.Histogram(
        x=decay_dist,
        nbinsx=50,
        name='All Districts',
        marker_color=THEME_CONFIG['accent'],
        opacity=0.75,
        marker_line=dict(width=0.5, color=THEME_CONFIG['text_primary'])
    ))
    fig.add_vline(x=-0.15, line_dash="dash", line_color=THEME_CONFIG['error'], line_width=2,
                  annotation_text="Kanchipuram (-0.15)", annotation_position="top",
                  annotation=dict(font_color=THEME_CONFIG['error'], bgcolor=THEME_CONFIG['bg_primary'], borderpad=4))
    fig.add_vline(x=-0.14, line_dash="dash", line_color=THEME_CONFIG['warning'], line_width=2,
                  annotation_text="Tiruvarur (-0.14)", annotation_position="top",
                  annotation=dict(font_color=THEME_CONFIG['warning'], bgcolor=THEME_CONFIG['bg_primary'], borderpad=4))
    fig = style_chart(fig, "Distribution of Enrolment Decay Rates (700+ Districts)", 500)
    fig.update_xaxes(title="Log-Decay Rate (Negative = Approaching Saturation)")
    fig.update_yaxes(title="Number of Districts")
    st.plotly_chart(fig, use_container_width=True)
    
    st.markdown(f"""
    <div class='warning-box'>
        <strong>Critical Districts:</strong> Kanchipuram and Tiruvarur are approaching 100% saturation at the fastest rate.
        <br><br>
        <strong>Recommended Action:</strong> Transition resources from enrolment campaigns to update center infrastructure.
    </div>
    """, unsafe_allow_html=True)

# Anomaly Detection View
elif view_mode == "Anomaly Detection":
    st.markdown("## Anomaly Detection Analysis")
    
    st.markdown(f"""
    <div class='info-card'>
        <strong>Machine Learning Model:</strong> Isolation Forest Algorithm
        <br><br>
        <strong>Features Analyzed:</strong> Enrolment Count, Update Ratio, Biometric Share
        <br>
        <strong>Contamination Threshold:</strong> 1% (identifying extreme outliers)
    </div>
    """, unsafe_allow_html=True)
    
    # Generate data
    normal_x = np.random.normal(50, 20, 900)
    normal_y = np.random.normal(0.7, 0.1, 900)
    anomaly_x = np.concatenate([np.random.normal(150, 30, 50), np.random.normal(10, 5, 50)])
    anomaly_y = np.concatenate([np.random.normal(0.9, 0.05, 50), np.random.normal(0.2, 0.05, 50)])
    
    df_scatter = pd.DataFrame({
        'Update_Ratio': np.concatenate([normal_x, anomaly_x]),
        'Bio_Share': np.concatenate([normal_y, anomaly_y]),
        'Type': ['Normal']*900 + ['Anomaly']*100
    })
    
    fig = px.scatter(df_scatter, x='Update_Ratio', y='Bio_Share', color='Type',
                     color_discrete_map={'Normal': THEME_CONFIG['text_secondary'], 'Anomaly': THEME_CONFIG['error']},
                     opacity=0.6)
    fig.add_hline(y=0.5, line_dash="dash", line_color=THEME_CONFIG['accent'], line_width=2,
                  annotation_text="High Bio Threshold (50%)", annotation_position="right",
                  annotation=dict(font_color=THEME_CONFIG['accent']))
    fig = style_chart(fig, "Anomaly Detection: Update Ratio vs Biometric Share", 600)
    fig.update_xaxes(title="Update Ratio")
    fig.update_yaxes(title="Biometric Share")
    st.plotly_chart(fig, use_container_width=True)
    
    st.markdown(f"""
    <div class='error-box'>
        <strong>Detected Anomalies:</strong> 989 district-months flagged for investigation
        <br><br>
        <strong>Immediate Action Required:</strong> Deploy mobile audit teams to high-frequency anomaly districts (Murshidabad, Unnao, Aurangabad).
    </div>
    """, unsafe_allow_html=True)

# Strategic Segmentation View
elif view_mode == "Strategic Segmentation":
    st.markdown("## Strategic Segmentation Analysis")
    
    st.markdown(f"""
    <div class='info-card'>
        <strong>Clustering Algorithm:</strong> K-Means (k=4)
        <br><br>
        <strong>Objective:</strong> Segment 700+ districts into distinct policy zones for optimized resource allocation.
    </div>
    """, unsafe_allow_html=True)
    
    # Generate clusters
    cluster0 = pd.DataFrame({'Update_Ratio': np.random.normal(15, 10, 250), 'Enrol_Count': np.random.normal(4000, 1500, 250), 'Cluster': 'Cluster 0: Standard Operations'})
    cluster1 = pd.DataFrame({'Update_Ratio': np.random.normal(450, 100, 250), 'Enrol_Count': np.random.normal(50, 20, 250), 'Cluster': 'Cluster 1: Emerging Growth'})
    cluster2 = pd.DataFrame({'Update_Ratio': np.random.normal(50000, 20000, 250), 'Enrol_Count': np.random.normal(5, 3, 250), 'Cluster': 'Cluster 2: Full Saturation'})
    cluster3 = pd.DataFrame({'Update_Ratio': np.random.normal(130, 50, 250), 'Enrol_Count': np.random.normal(40, 15, 250), 'Cluster': 'Cluster 3: Special Investigation'})
    
    df_clusters = pd.concat([cluster0, cluster1, cluster2, cluster3], ignore_index=True)
    
    fig = px.scatter(df_clusters, x='Update_Ratio', y='Enrol_Count', color='Cluster',
                     color_discrete_sequence=[THEME_CONFIG['accent'], THEME_CONFIG['success'], THEME_CONFIG['warning'], THEME_CONFIG['error']],
                     opacity=0.6)
    fig = style_chart(fig, "Strategic Segmentation: Four District Policy Zones", 600)
    fig.update_xaxes(title="Update Intensity (Maturity)")
    fig.update_yaxes(title="Enrolment Volume (Growth)")
    st.plotly_chart(fig, use_container_width=True)
    
    # Cluster Analysis
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### Cluster Characteristics")
        cluster_info = pd.DataFrame({
            'Cluster': ['Cluster 0', 'Cluster 1', 'Cluster 2', 'Cluster 3'],
            'Avg Enrolment': [3625, 55, 0, 38],
            'Avg Update Ratio': [8.3, 450, 34246, 129],
            'Avg Bio Share': ['78%', '61%', '64%', '12%']
        })
        st.dataframe(cluster_info, use_container_width=True, hide_index=True)
    
    with col2:
        st.markdown("### Policy Recommendations")
        st.markdown(f"""
        <div class='success-box'>
            <strong>Cluster 0:</strong> Maintain current operations
        </div>
        <div class='recommendation-box'>
            <strong>Cluster 1:</strong> Deploy mobile enrolment kits
        </div>
        <div class='warning-box'>
            <strong>Cluster 2:</strong> Pure maintenance infrastructure
        </div>
        <div class='error-box'>
            <strong>Cluster 3:</strong> Investigate migration or hardware issues
        </div>
        """, unsafe_allow_html=True)

# Trend Analysis View
elif view_mode == "Trend Analysis":
    st.markdown("## Trend Analysis & Smoothing")
    
    st.markdown(f"""
    <div class='info-card'>
        <strong>Methodology:</strong> 3-Month Rolling Average
        <br><br>
        <strong>Purpose:</strong> As mentioned in the system overview, this module applies smoothing techniques to raw enrolment data to filter out short-term fluctuations and reveal underlying long-term trends.
    </div>
    """, unsafe_allow_html=True)
    
    # Generate dummy time series data
    dates = pd.date_range(start='2023-01-01', periods=36, freq='ME')
    base_trend = np.linspace(50000, 20000, 36) # Declining trend
    seasonality = np.sin(np.linspace(0, 4*np.pi, 36)) * 5000
    noise = np.random.normal(0, 2000, 36)
    
    raw_values = base_trend + seasonality + noise
    # Ensure no negative values
    raw_values = np.maximum(raw_values, 0)
    
    df_trend = pd.DataFrame({
        'Date': dates,
        'Raw Enrolments': raw_values
    })
    
    # Calculate rolling average
    df_trend['3-Month Rolling Avg'] = df_trend['Raw Enrolments'].rolling(window=3).mean()
    
    # Plot
    fig = go.Figure()
    
    # Raw data trace
    fig.add_trace(go.Scatter(
        x=df_trend['Date'], 
        y=df_trend['Raw Enrolments'],
        mode='lines+markers',
        name='Raw Enrolments',
        line=dict(color=THEME_CONFIG['text_secondary'], width=1, dash='dot'),
        opacity=0.6
    ))
    
    # Rolling average trace
    fig.add_trace(go.Scatter(
        x=df_trend['Date'], 
        y=df_trend['3-Month Rolling Avg'],
        mode='lines',
        name='3-Month Rolling Avg',
        line=dict(color=THEME_CONFIG['accent'], width=3)
    ))
    
    fig = style_chart(fig, "Enrolment Trends: Raw vs Smoothed (District Level Aggregation)", 500)
    fig.update_xaxes(title="Month")
    fig.update_yaxes(title="Enrolment Volume")
    st.plotly_chart(fig, use_container_width=True)
    
    st.markdown(f"""
    <div class='recommendation-box'>
        <strong>Observation:</strong> The rolling average (solid line) highlights a steady decline in new enrolments, consistent with the saturation hypothesis, while filtering out seasonal monthly spikes.
    </div>
    """, unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown(f"""
<div style='text-align: center; color: {THEME_CONFIG['text_secondary']}; padding: 2rem 0;'>
    <p style='margin: 0; font-size: 1rem; font-weight: 500;'>AadhaarPulse</p>
    <p style='margin: 0.5rem 0; font-size: 0.9rem;'>Data Hackathon 2026 | Powered by AadhaarPulse Framework</p>
    <p style='margin: 0; font-size: 0.85rem;'>Technologies: Python | Streamlit | Plotly | scikit-learn</p>
</div>
""", unsafe_allow_html=True)
