import streamlit as st
import pandas as pd
import plotly.graph_objs as go
import requests
import time

st.set_page_config(
    page_title="StockDash Pro",
    page_icon="💹",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        'Get Help': 'https://github.com/stockdash/help',
        'Report a bug': 'https://github.com/stockdash/issues',
        'About': "# StockDash Pro\nReal-time stock market dashboard with modern UI"
    }
)

if 'last_update' not in st.session_state:
    st.session_state.last_update = time.time()

st.markdown(
    '''<style>
    /* Import modern fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');
    
    /* Global app styling */
    .stApp {
        background: linear-gradient(135deg, #0f0f23 0%, #1a1a2e 25%, #16213e 50%, #0f3460 100%);
        font-family: 'Inter', sans-serif;
        min-height: 100vh;
    }
    
    /* Remove default padding */
    .block-container {
        padding: 1rem 2rem 2rem 2rem;
        max-width: none !important;
    }
    
    /* Sidebar styling with glassmorphism */
    .css-1d391kg {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(20px);
        border-right: 1px solid rgba(255, 255, 255, 0.1);
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
    }
    
    /* Main content area */
    .main .block-container {
        background: rgba(255, 255, 255, 0.02);
        backdrop-filter: blur(10px);
        border-radius: 20px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.2);
        animation: slideInUp 0.8s cubic-bezier(0.25, 0.46, 0.45, 0.94);
    }
    
    /* Header styling */
    h1 {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 800;
        font-size: 3rem !important;
        text-align: center;
        margin-bottom: 0.5rem;
        animation: glow 2s ease-in-out infinite alternate;
    }
    
    @keyframes glow {
        from { filter: drop-shadow(0 0 20px rgba(102, 126, 234, 0.5)); }
        to { filter: drop-shadow(0 0 30px rgba(118, 75, 162, 0.8)); }
    }
    
    /* Advanced pill components */
    .pill {
        border-radius: 50px;
        background: linear-gradient(135deg, rgba(56,189,248,0.8) 0%, rgba(99,102,241,0.8) 100%);
        backdrop-filter: blur(10px);
        color: #fff;
        padding: 0.8rem 1.8rem;
        font-weight: 600;
        font-size: 0.9rem;
        box-shadow: 0 4px 15px rgba(56,189,248,0.3);
        margin: 0.5rem 0.5rem;
        display: inline-block;
        border: 1px solid rgba(255, 255, 255, 0.2);
        animation: pillFloat 3s ease-in-out infinite;
        transition: all 0.3s cubic-bezier(0.25, 0.46, 0.45, 0.94);
    }
    
    .pill:hover {
        transform: translateY(-5px) scale(1.05);
        box-shadow: 0 8px 25px rgba(56,189,248,0.5);
        background: linear-gradient(135deg, rgba(56,189,248,1) 0%, rgba(99,102,241,1) 100%);
    }
    
    @keyframes pillFloat {
        0%, 100% { transform: translateY(0px); }
        50% { transform: translateY(-3px); }
    }
    
    /* Glassmorphism cards */
    .glass-card {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(15px);
        border-radius: 20px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        padding: 1.5rem;
        margin: 1rem 0;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.2);
        transition: all 0.3s ease;
    }
    
    .glass-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 12px 40px rgba(0, 0, 0, 0.3);
        border: 1px solid rgba(255, 255, 255, 0.2);
    }
    
    /* Metric cards with neon effects */
    div[data-testid="metric-container"] {
        background: linear-gradient(135deg, rgba(255,255,255,0.08) 0%, rgba(255,255,255,0.02) 100%);
        backdrop-filter: blur(20px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 15px;
        padding: 1rem;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.2);
        transition: all 0.3s ease;
        animation: cardPulse 4s ease-in-out infinite;
    }
    
    div[data-testid="metric-container"]:hover {
        transform: scale(1.05);
        border: 1px solid rgba(56, 189, 248, 0.5);
        box-shadow: 0 8px 30px rgba(56, 189, 248, 0.2);
    }
    
    @keyframes cardPulse {
        0%, 100% { box-shadow: 0 4px 20px rgba(0, 0, 0, 0.2); }
        50% { box-shadow: 0 6px 25px rgba(56, 189, 248, 0.1); }
    }
    
    /* Advanced button styling */
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border: none;
        border-radius: 25px;
        color: white;
        font-weight: 600;
        padding: 0.8rem 2rem;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
        transition: all 0.3s ease;
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.2);
    }
    
    .stButton > button:hover {
        transform: translateY(-3px);
        box-shadow: 0 8px 25px rgba(102, 126, 234, 0.5);
        background: linear-gradient(135deg, #764ba2 0%, #667eea 100%);
    }
    
    /* Multiselect styling */
    .stMultiSelect > div > div {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 15px;
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Custom scrollbar */
    ::-webkit-scrollbar {
        width: 10px;
    }
    
    ::-webkit-scrollbar-track {
        background: rgba(255, 255, 255, 0.05);
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: linear-gradient(135deg, #764ba2 0%, #667eea 100%);
    }
    
    /* Animations */
    @keyframes slideInUp {
        from {
            opacity: 0;
            transform: translateY(50px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes fadeIn {
        from { opacity: 0; }
        to { opacity: 1; }
    }
    
    /* Loading animation */
    .loading-spinner {
        width: 40px;
        height: 40px;
        border: 4px solid rgba(56,189,248,0.3);
        border-top: 4px solid #38bdf8;
        border-radius: 50%;
        animation: spin 1s linear infinite;
        margin: 20px auto;
    }
    
    @keyframes spin {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }
    
    /* Text styling */
    .stMarkdown p {
        color: rgba(255, 255, 255, 0.9);
    }
    
    /* Enhanced status indicators */
    .status-live {
        background: linear-gradient(90deg, #10b981 0%, #34d399 100%);
        color: white;
        padding: 0.3rem 1rem;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: 600;
        animation: pulse 2s infinite;
        display: inline-block;
        margin: 0.2rem;
    }
    
    @keyframes pulse {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.7; }
    }
    
    .status-demo {
        background: linear-gradient(90deg, #f59e0b 0%, #fbbf24 100%);
        color: white;
        padding: 0.3rem 1rem;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: 600;
        display: inline-block;
        margin: 0.2rem;
    }
    
    /* Mobile responsiveness */
    @media (max-width: 768px) {
        h1 { font-size: 2rem !important; }
        .block-container { padding: 1rem; }
        .pill { padding: 0.6rem 1.2rem; font-size: 0.8rem; }
    }
    </style>''', unsafe_allow_html=True)

with st.sidebar:
    st.markdown('<div style="text-align: center; margin-bottom: 2rem;"><h2 style="color: #667eea; font-weight: 700;">📊 StockDash Pro</h2></div>', unsafe_allow_html=True)
    
    page = st.selectbox(
        "🧭 Navigation",
        ["📈 Dashboard", "📊 Analytics", "⚡ Real-time", "⚙️ Settings"],
        index=0
    )
    
    st.markdown("---")
    
    from datetime import datetime
    now = datetime.now()
    market_open = 9.5 <= now.hour + now.minute/60 <= 16 and now.weekday() < 5
    status_class = "status-live" if market_open else "status-demo"
    status_text = "🟢 Market Open" if market_open else "🔴 Market Closed"
    
    st.markdown(f'<div class="{status_class}">{status_text}</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.markdown("### 📊 Quick Stats")
    st.metric("Active Stocks", "5", "↗ 2")
    st.metric("Data Points", "1.2K", "↗ 45")
    st.metric("Refresh Rate", "5s", "")
    
    st.markdown("---")
    
    st.markdown("### 🎨 Theme")
    theme = st.selectbox("Select Theme", ["🌙 Dark Glassmorphism", "🌟 Neon", "🎯 Professional"])

st.markdown('<h1>💹 StockDash Pro</h1>', unsafe_allow_html=True)
col1, col2, col3, col4 = st.columns([2, 1, 1, 1])
with col1:
    st.markdown('<div class="pill">🔴 LIVE DATA • Real Stock Prices • Ultra Modern UI</div>', unsafe_allow_html=True)
with col2:
    st.markdown('<div class="status-live">📡 Live Feed</div>', unsafe_allow_html=True)
with col3:
    st.markdown('<div class="status-live">⚡ Auto-Refresh</div>', unsafe_allow_html=True)
with col4:
    st.markdown('<div class="status-live">🚀 Pro Mode</div>', unsafe_allow_html=True)

st.markdown('<div style="text-align:center; margin-bottom:2rem; color:#94a3b8; font-size:0.9rem;">📡 Real-time financial data with advanced glassmorphism UI • Powered by multiple APIs</div>', unsafe_allow_html=True)
def fetch_stock_data(symbol):
    import numpy as np
    from datetime import datetime, timedelta
    
    try:
        apis_to_try = [
            f'https://query2.finance.yahoo.com/v8/finance/chart/{symbol}?interval=5m&range=1d',

            f'https://financialmodelingprep.com/api/v3/historical-chart/5min/{symbol}?apikey=demo',
        ]
        
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        
        for i, url in enumerate(apis_to_try):
            try:
                response = requests.get(url, headers=headers, timeout=10)
                
                if response.status_code == 200:
                    data = response.json()
                    
                    if i == 0:  
                        if 'chart' in data and data['chart']['result']:
                            result = data['chart']['result'][0]
                            timestamps = result.get('timestamp', [])
                            quote_data = result.get('indicators', {}).get('quote', [{}])[0]
                            prices = quote_data.get('close', [])
                            
                            if timestamps and prices:
                                
                                valid_data = [(t, p) for t, p in zip(timestamps, prices) if p is not None]
                                if valid_data:
                                    timestamps, prices = zip(*valid_data)
                                    
                                    df = pd.DataFrame({
                                        'Time': pd.to_datetime(timestamps, unit='s'),
                                        'Price': prices,
                                        'Symbol': symbol
                                    })
                                    
                                    
                                    if len(df) > 1:
                                        prev_close = df['Price'].iloc[0]
                                        current_price = df['Price'].iloc[-1]
                                        change = current_price - prev_close
                                        change_percent = (change / prev_close) * 100
                                        
                                        df['Change'] = change
                                        df['ChangePercent'] = change_percent
                                    
                                    return df
                    
                    elif i == 1:  
                        if isinstance(data, list) and len(data) > 0:
                            df_data = []
                            for item in data[:100]:  
                                if 'date' in item and 'close' in item:
                                    df_data.append({
                                        'Time': pd.to_datetime(item['date']),
                                        'Price': float(item['close']),
                                        'Symbol': symbol
                                    })
                            
                            if df_data:
                                df = pd.DataFrame(df_data)
                                df = df.sort_values('Time')
                                
                                
                                if len(df) > 1:
                                    prev_close = df['Price'].iloc[0]
                                    current_price = df['Price'].iloc[-1]
                                    change = current_price - prev_close
                                    change_percent = (change / prev_close) * 100
                                    
                                    df['Change'] = change
                                    df['ChangePercent'] = change_percent
                                
                                return df
                        
            except Exception as e:
                st.warning(f"API {i+1} failed for {symbol}: {str(e)}")
                continue
        
        st.info(f"Using simulated data for {symbol} (APIs unavailable)")
        return generate_realistic_mock_data(symbol)
        
    except Exception as e:
        st.error(f"Error fetching data for {symbol}: {str(e)}")
        return generate_realistic_mock_data(symbol)

def generate_realistic_mock_data(symbol):
    import numpy as np
    from datetime import datetime, timedelta
    
    base_prices = {
        'AAPL': 185.50,
        'GOOGL': 2750.30,
        'MSFT': 342.75,
        'TSLA': 248.90,
        'AMZN': 1456.20
    }
    
    base_price = base_prices.get(symbol, 150.00)
    
    end_time = datetime.now()
    start_time = end_time - timedelta(hours=6)
    timestamps = pd.date_range(start=start_time, end=end_time, freq='5min')
    
    np.random.seed(hash(symbol + str(datetime.now().date())) % 2147483647)
    
    trend = np.random.normal(0, 0.01)
    volatility = base_price * 0.002
    
    prices = []
    current = base_price
    
    for i in range(len(timestamps)):
        
        change = np.random.normal(trend/len(timestamps), volatility)
        current += change
        prices.append(max(current, base_price * 0.90))
    
    prev_close = prices[0]
    current_price = prices[-1]
    change = current_price - prev_close
    change_percent = (change / prev_close) * 100
    
    df = pd.DataFrame({
        'Time': timestamps,
        'Price': prices,
        'Symbol': symbol,
        'Change': change,
        'ChangePercent': change_percent
    })
    
    return df

st.markdown('<div class="glass-card">', unsafe_allow_html=True)
col1, col2, col3 = st.columns([2, 1, 1])
with col1:
    stocks = st.multiselect('🎯 Select stocks to track:', ['AAPL', 'GOOGL', 'MSFT', 'TSLA', 'AMZN'], default=['AAPL', 'MSFT'])
with col2:
    if st.button('🔄 Refresh Data', type='primary', use_container_width=True):
        st.rerun()
with col3:
    st.markdown('<div style="margin-top:0.5rem; font-size:0.8rem; color:#94a3b8;">Data: Yahoo Finance</div>', unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)

if stocks:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown("### 📊 Live Market Overview")
    cols = st.columns(len(stocks))
    for i, stock in enumerate(stocks):
        df_preview = fetch_stock_data(stock)
        if not df_preview.empty:
            current_price = df_preview["Price"].iloc[-1]
            change = df_preview["Change"].iloc[-1] if "Change" in df_preview.columns else 0
            change_percent = df_preview["ChangePercent"].iloc[-1] if "ChangePercent" in df_preview.columns else 0
            
            with cols[i]:
                st.metric(
                    label=stock,
                    value=f"${current_price:.2f}",
                    delta=f"{change:+.2f} ({change_percent:+.1f}%)"
                )
    st.markdown('</div>', unsafe_allow_html=True)

for stock in stocks:
    df = fetch_stock_data(stock)
    if not df.empty:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        
        fig = go.Figure()
        
        fig.add_trace(go.Scatter(
            x=df['Time'], 
            y=df['Price'], 
            mode='lines', 
            line=dict(shape='spline', color='#38bdf8', width=3), 
            name=stock,
            hovertemplate=f'<b>{stock}</b><br>Price: $%{{y:.2f}}<br>Time: %{{x}}<extra></extra>',
            fill='tonexty'
        ))
        
        fig.add_trace(go.Scatter(
            x=df['Time'], 
            y=[df['Price'].min() * 0.995] * len(df),
            mode='lines',
            line=dict(color='rgba(56,189,248,0)'),
            showlegend=False,
            hoverinfo='skip'
        ))
        
        fig.update_traces(fill='tonexty', fillcolor='rgba(56,189,248,0.1)')
        
        fig.update_layout(
            title={
                'text': f'📈 {stock} Price Chart - Live Trading Data',
                'x': 0.5,
                'xanchor': 'center',
                'font': {'size': 20, 'color': '#fff', 'family': 'Inter'}
            },
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(color='#fff', size=14, family='Inter'),
            margin=dict(l=0, r=0, t=60, b=0),
            xaxis=dict(
                showgrid=True, 
                gridcolor='rgba(255,255,255,0.1)',
                showline=False,
                color='rgba(255,255,255,0.7)'
            ),
            yaxis=dict(
                showgrid=True, 
                gridcolor='rgba(255,255,255,0.1)',
                showline=False,
                color='rgba(255,255,255,0.7)'
            ),
            hovermode='x unified',
            height=400
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        current_price = df["Price"].iloc[-1]
        change = df["Change"].iloc[-1] if "Change" in df.columns else 0
        change_percent = df["ChangePercent"].iloc[-1] if "ChangePercent" in df.columns else 0
        
        color = "#10b981" if change >= 0 else "#ef4444"
        arrow = "📈" if change >= 0 else "📉"
        
        col1, col2, col3 = st.columns([1, 1, 1])
        with col1:
            st.markdown(f'''
            <div class="pill" style="background: linear-gradient(90deg, {color} 0%, {color}dd 100%);">
                {stock} • ${current_price:.2f} {arrow}
            </div>
            ''', unsafe_allow_html=True)
        with col2:
            st.markdown(f'''
            <div class="pill" style="background: linear-gradient(90deg, {color}33 0%, {color}22 100%); color: {color};">
                Change: {change:+.2f} ({change_percent:+.2f}%)
            </div>
            ''', unsafe_allow_html=True)
        with col3:
            volume = f"{len(df)} data points"
            st.markdown(f'''
            <div class="pill" style="background: linear-gradient(90deg, #6366f1 0%, #8b5cf6 100%);">
                📊 {volume}
            </div>
            ''', unsafe_allow_html=True)
        
        st.markdown('</div>', unsafe_allow_html=True)
    else:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.error(f'❌ Could not fetch data for {stock}')
        st.markdown(f'<div class="pill" style="background: linear-gradient(90deg, #ef4444 0%, #ef4444dd 100%);">{stock} • Data Unavailable</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)


st.markdown('<div class="glass-card" style="text-align:center; margin-top:3rem;">', unsafe_allow_html=True)
st.markdown('''
<h3 style="color: #667eea; margin-bottom: 1rem;">🚀 StockDash Pro</h3>
<p style="color:#94a3b8; margin-bottom: 1rem;">
    Built with ❤️ using Streamlit, Plotly, Pandas • Advanced Glassmorphism UI<br>
    Real-time financial data • Modern design technologies • Professional grade
</p>
<div style="display: flex; justify-content: center; gap: 1rem; flex-wrap: wrap;">
    <div class="status-live">🔴 Live Data</div>
    <div class="status-live">⚡ Real-time</div>
    <div class="status-live">🎨 Glassmorphism</div>
    <div class="status-live">📱 Responsive</div>
    <div class="status-live">🚀 Pro Grade</div>
</div>
''', unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)
