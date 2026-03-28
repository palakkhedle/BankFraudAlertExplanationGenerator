import streamlit as st
import json
import time
from datetime import datetime
from utils.api_client import APIClient

st.set_page_config(
    page_title="AI Fraud Alert Explainer",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        text-align: center;
        color: #666;
        margin-bottom: 2rem;
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        text-align: center;
    }
    .explanation-box {
        background: #f8f9fa;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 4px solid #667eea;
        margin: 1rem 0;
        color: #1f2937;
    }
    .audience-badge {
        display: inline-block;
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-size: 0.875rem;
        font-weight: 600;
        margin-right: 0.5rem;
    }
    .customer-badge { background: #3b82f6; color: white; }
    .staff-badge { background: #8b5cf6; color: white; }
    .technical-badge { background: #10b981; color: white; }
    .executive-badge { background: #f59e0b; color: white; }
</style>
""", unsafe_allow_html=True)

@st.cache_resource
def get_api_client():
    """Initialize API client with caching."""
    return APIClient(base_url="http://localhost:8000")

def display_header():
    """Display application header."""
    st.markdown('<h1 class="main-header">🛡️ AI Fraud Alert Explainer</h1>', unsafe_allow_html=True)
    st.markdown(
        '<p class="sub-header">LLM-Powered Banking Fraud Alert Explanation Generator with Intelligent Guardrails</p>',
        unsafe_allow_html=True
    )
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown('<div class="metric-card">✨ GPT-4 Powered</div>', unsafe_allow_html=True)
    with col2:
        st.markdown('<div class="metric-card">🛡️ Guardrails Enabled</div>', unsafe_allow_html=True)
    with col3:
        st.markdown('<div class="metric-card">🌍 Multi-Language</div>', unsafe_allow_html=True)
    with col4:
        st.markdown('<div class="metric-card">📊 Quality Analysis</div>', unsafe_allow_html=True)

def display_sidebar():
    """Display sidebar with configuration options."""
    with st.sidebar:
        st.header("⚙️ Configuration")
        
        api_client = get_api_client()
        if api_client.health_check():
            st.success("✅ Backend Connected")
        else:
            st.error("❌ Backend Offline")
            st.info("Start backend: `cd backend && uvicorn app.main:app --reload`")
        
        st.divider()
        
        st.subheader("🌍 Language Settings")
        language = st.selectbox(
            "Output Language",
            ["English", "Spanish", "French", "German", "Italian", "Portuguese", 
             "Hindi", "Chinese", "Japanese", "Arabic"],
            index=0
        )
        
        st.divider()
        
        st.subheader("🎛️ LLM Parameters")
        temperature = st.slider(
            "Temperature",
            min_value=0.0,
            max_value=1.0,
            value=0.7,
            step=0.1,
            help="Higher values = more creative, Lower values = more deterministic"
        )
        
        max_tokens = st.slider(
            "Max Tokens",
            min_value=100,
            max_value=1000,
            value=500,
            step=50,
            help="Maximum length of each explanation"
        )
        
        st.divider()
        
        st.subheader("👥 Target Audiences")
        audiences = st.multiselect(
            "Select Audiences",
            ["customer", "staff", "technical", "executive"],
            default=["customer", "staff", "technical", "executive"]
        )
        
        return {
            "language": language,
            "temperature": temperature,
            "max_tokens": max_tokens,
            "audiences": audiences
        }

def display_alert_input(api_client):
    """Display alert input section."""
    st.header("📥 Fraud Alert Input")
    
    input_mode = st.radio(
        "Input Mode",
        ["Sample Alerts", "Custom JSON"],
        horizontal=True
    )
    
    alert_data = None
    
    if input_mode == "Sample Alerts":
        try:
            sample_alerts = api_client.get_sample_alerts()
            
            alert_options = {f"{alert['name']} ({alert['severity'].upper()})": alert 
                           for alert in sample_alerts}
            
            selected_alert_name = st.selectbox(
                "Select Sample Alert",
                options=list(alert_options.keys())
            )
            
            if selected_alert_name:
                selected_alert = alert_options[selected_alert_name]
                alert_data = selected_alert['alert']
                
                with st.expander("📋 Alert Preview", expanded=True):
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("Alert ID", alert_data['alertId'])
                    with col2:
                        st.metric("Risk Score", f"{alert_data['riskScore']}/100")
                    with col3:
                        st.metric("Indicators", len(alert_data['fraudIndicators']))
                    
                    st.json(alert_data, expanded=False)
        
        except Exception as e:
            st.error(f"Failed to load sample alerts: {str(e)}")
    
    else:
        json_input = st.text_area(
            "Paste Alert JSON",
            height=300,
            placeholder='{"alertId": "FRD-001", "fraudIndicators": [...], ...}'
        )
        
        if json_input:
            try:
                alert_data = json.loads(json_input)
                st.success("✅ Valid JSON")
            except json.JSONDecodeError as e:
                st.error(f"❌ Invalid JSON: {str(e)}")
    
    return alert_data

def display_explanations(result):
    """Display generated explanations."""
    st.header("🤖 AI-Generated Explanations")
    
    explanations = result.get('explanations', {})
    sentiment_analysis = result.get('sentiment_analysis', {})
    processing_time = result.get('processing_time', 0)
    
    st.info(f"⏱️ Generated in {processing_time:.2f} seconds")
    
    audience_config = {
        'customer': {'emoji': '👤', 'color': 'customer-badge', 'label': 'Customer'},
        'staff': {'emoji': '👔', 'color': 'staff-badge', 'label': 'Staff'},
        'technical': {'emoji': '⚙️', 'color': 'technical-badge', 'label': 'Technical'},
        'executive': {'emoji': '📊', 'color': 'executive-badge', 'label': 'Executive'}
    }
    
    tabs = st.tabs([f"{config['emoji']} {config['label']}" 
                    for config in audience_config.values()])
    
    for idx, (audience, config) in enumerate(audience_config.items()):
        if audience in explanations:
            with tabs[idx]:
                explanation_data = explanations[audience]
                
                st.markdown(
                    f'<span class="audience-badge {config["color"]}">{config["emoji"]} {config["label"]}</span>',
                    unsafe_allow_html=True
                )
                
                st.markdown(
                    f'<div class="explanation-box">{explanation_data["explanation"]}</div>',
                    unsafe_allow_html=True
                )
                
                col1, col2 = st.columns([2, 1])
                
                with col1:
                    if st.button(f"📋 Copy {config['label']} Explanation", key=f"copy_{audience}"):
                        st.code(explanation_data["explanation"], language=None)
                        st.success("✅ Copied to display!")
                    
                    if st.button(f"💾 Download {config['label']} Explanation", key=f"download_{audience}"):
                        st.download_button(
                            label="Download as TXT",
                            data=explanation_data["explanation"],
                            file_name=f"fraud_alert_{audience}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                            mime="text/plain",
                            key=f"dl_btn_{audience}"
                        )
                
                with col2:
                    metadata = explanation_data.get('metadata', {})
                    st.caption(f"**Model:** {metadata.get('model', 'N/A')}")
                    st.caption(f"**Tokens:** {metadata.get('tokens', 'N/A')}")
                    st.caption(f"**Language:** {metadata.get('language', 'N/A')}")
                
                if audience in sentiment_analysis:
                    with st.expander("📊 Quality Metrics"):
                        sentiment = sentiment_analysis[audience]
                        
                        col1, col2, col3 = st.columns(3)
                        with col1:
                            st.metric("Empathy", f"{sentiment['empathy_score']}/10")
                        with col2:
                            st.metric("Professionalism", f"{sentiment['professionalism_score']}/10")
                        with col3:
                            st.metric("Clarity", f"{sentiment['clarity_score']}/10")
                        
                        st.caption(f"**Sentiment:** {sentiment['sentiment'].title()}")

def main():
    """Main application function."""
    
    display_header()
    
    config = display_sidebar()
    
    api_client = get_api_client()
    
    alert_data = display_alert_input(api_client)
    
    st.divider()
    
    if st.button("🚀 Generate AI Explanations", type="primary", use_container_width=True):
        if not alert_data:
            st.error("❌ Please select or enter a fraud alert first!")
            return
        
        if not config['audiences']:
            st.error("❌ Please select at least one target audience!")
            return
        
        try:
            with st.spinner("🤖 AI is analyzing the fraud alert and generating explanations..."):
                result = api_client.generate_explanations(
                    alert_data=alert_data,
                    audiences=config['audiences'],
                    language=config['language'],
                    temperature=config['temperature'],
                    max_tokens=config['max_tokens']
                )
            
            st.success("✅ Explanations generated successfully!")
            
            st.session_state['last_result'] = result
            
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")
            st.info("💡 Make sure the backend is running: `cd backend && uvicorn app.main:app --reload`")
    
    if 'last_result' in st.session_state:
        st.divider()
        display_explanations(st.session_state['last_result'])
    
    st.divider()
    
    with st.expander("ℹ️ About This Application"):
        st.markdown("""
        ### 🛡️ AI-Powered Fraud Alert Explanation Generator
        
        This application uses **GPT-4** to transform technical banking fraud alerts into clear, 
        actionable explanations tailored for different audiences.
        
        **Key Features:**
        - 🤖 **LLM-Powered Generation** - OpenAI GPT-4 integration
        - 🛡️ **Intelligent Guardrails** - PII removal, tone validation, hallucination detection
        - 👥 **Multi-Audience Support** - Customer, Staff, Technical, Executive views
        - 🌍 **Multi-Language** - 10+ languages supported
        - 📊 **Quality Analysis** - Sentiment and tone scoring
        
        **Built for AI Friday Event**
        
        **Tech Stack:** FastAPI + Streamlit + OpenAI GPT-4
        """)

if __name__ == "__main__":
    main()
