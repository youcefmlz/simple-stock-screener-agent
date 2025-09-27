import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import json
import time
from graph_utils import run_query
from tool import simple_screener

# Page configuration
st.set_page_config(
    page_title="🚀 AI Stock Screener",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        margin-bottom: 2rem;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #667eea;
    }
    .chat-message {
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 1rem 0;
    }
    .user-message {
        background-color: #e3f2fd;
        border-left: 4px solid #2196f3;
    }
    .ai-message {
        background-color: #f3e5f5;
        border-left: 4px solid #9c27b0;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []
if "thread_id" not in st.session_state:
    st.session_state.thread_id = "web_interface"

# Header
st.markdown('<h1 class="main-header">🚀 AI Stock Screener</h1>', unsafe_allow_html=True)
st.markdown("### Powered by LangGraph & Ollama")

# Sidebar with predefined screeners
with st.sidebar:
    st.header("📊 Quick Screens")
    
    # Predefined screener options
    screener_options = {
        "Aggressive Small Caps": "aggressive_small_caps",
        "Day Gainers": "day_gainers", 
        "Day Losers": "day_losers",
        "Growth Technology Stocks": "growth_technology_stocks",
        "Most Active": "most_actives",
        "Most Shorted Stocks": "most_shorted_stocks",
        "Small Cap Gainers": "small_cap_gainers",
        "Undervalued Growth Stocks": "undervalued_growth_stocks",
        "Undervalued Large Caps": "undervalued_large_caps",
        "Conservative Foreign Funds": "conservative_foreign_funds",
        "High Yield Bond": "high_yield_bond",
        "Portfolio Anchors": "portfolio_anchors",
        "Solid Large Growth Funds": "solid_large_growth_funds",
        "Solid Midcap Growth Funds": "solid_midcap_growth_funds",
        "Top Mutual Funds": "top_mutual_funds"
    }
    
    selected_screener = st.selectbox("Choose a screener:", list(screener_options.keys()))
    
    if st.button("🔍 Run Screener", type="primary"):
        query = f"bring me a list of {selected_screener.lower()}"
        with st.spinner("Running screener..."):
            try:
                result = run_query(query, st.session_state.thread_id)
                st.session_state.messages.append({"role": "user", "content": query})
                st.session_state.messages.append({"role": "assistant", "content": result})
                st.rerun()
            except Exception as e:
                st.error(f"Error running screener: {str(e)}")
    
    st.divider()
    
    # Direct tool access
    st.header("🛠️ Direct Tool Access")
    screen_type = st.selectbox("Screen Type:", list(screener_options.values()))
    offset = st.number_input("Offset:", min_value=0, value=0)
    
    if st.button("Run Direct Tool"):
        with st.spinner("Running tool..."):
            try:
                result = simple_screener(screen_type, offset)
                st.success("Tool executed successfully!")
                st.text_area("Result:", result, height=200)
            except Exception as e:
                st.error(f"Error: {str(e)}")

# Main content area
col1, col2 = st.columns([2, 1])

with col1:
    st.header("💬 Chat Interface")
    
    # Chat input
    if prompt := st.chat_input("Ask me about stocks, screeners, or market analysis..."):
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        # Display user message
        with st.chat_message("user"):
            st.write(prompt)
        
        # Generate AI response
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                try:
                    response = run_query(prompt, st.session_state.thread_id)
                    st.write(response)
                    st.session_state.messages.append({"role": "assistant", "content": response})
                except Exception as e:
                    st.error(f"Error: {str(e)}")
    
    # Display chat history
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.write(message["content"])

with col2:
    st.header("📊 Market Overview")
    
    # Quick stats (placeholder - you can enhance this with real data)
    st.metric("Market Status", "Open", "📈")
    st.metric("Active Screeners", "15", "🔍")
    st.metric("AI Responses", len([m for m in st.session_state.messages if m["role"] == "assistant"]), "🤖")
    
    st.divider()
    
    # Recent results visualization
    if st.session_state.messages:
        st.subheader("📈 Recent Activity")
        
        # Simple activity chart
        activity_data = {
            "User Queries": len([m for m in st.session_state.messages if m["role"] == "user"]),
            "AI Responses": len([m for m in st.session_state.messages if m["role"] == "assistant"])
        }
        
        fig = px.bar(
            x=list(activity_data.keys()), 
            y=list(activity_data.values()),
            title="Session Activity",
            color=list(activity_data.values()),
            color_continuous_scale="viridis"
        )
        fig.update_layout(showlegend=False, height=300)
        st.plotly_chart(fig, use_container_width=True)

# Footer
st.divider()
st.markdown("""
<div style='text-align: center; color: #666; padding: 1rem;'>
    <p>🚀 AI Stock Screener powered by LangGraph & Ollama</p>
    <p>Built with ❤️ using Streamlit</p>
</div>
""", unsafe_allow_html=True)

# Add some example queries
if not st.session_state.messages:
    st.info("💡 **Try these example queries:**")
    examples = [
        "Show me the most active stocks today",
        "Find me undervalued growth stocks", 
        "What are the best dividend stocks?",
        "Bring me aggressive small cap stocks",
        "Show me technology stocks with high growth potential"
    ]
    
    cols = st.columns(len(examples))
    for i, example in enumerate(examples):
        with cols[i]:
            if st.button(f"💬 {example[:30]}...", help=example):
                st.session_state.messages.append({"role": "user", "content": example})
                with st.spinner("Thinking..."):
                    try:
                        response = run_query(example, st.session_state.thread_id)
                        st.session_state.messages.append({"role": "assistant", "content": response})
                        st.rerun()
                    except Exception as e:
                        st.error(f"Error: {str(e)}")
