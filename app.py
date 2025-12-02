import streamlit as st
import os
from dotenv import load_dotenv
from engine import DealEngine

# 1. Load environment variables (API Keys) from .env file
load_dotenv()

# Page Configuration
st.set_page_config(page_title="GenAI Deal Intelligence Engine", layout="wide")
st.title("GenAI Deal Intelligence Engine")
st.markdown("### Automated Investment Screening with RAG + Llama 3")

# 2. Check for API Key
if not os.getenv("GROQ_API_KEY"):
    st.error("⚠️ Error: GROQ_API_KEY not found. Please create a .env file with your key.")
    st.stop()

# Sidebar Inputs
with st.sidebar:
    st.header("Data Sources")
    st.success("API Key loaded securely from .env")
    
    uploaded_files = st.file_uploader("Upload Pitch Deck (PDF)", type="pdf", accept_multiple_files=True)
    url_input = st.text_area("Company URLs (one per line)", placeholder="https://example.com")
    
    analyze_btn = st.button("Initialize Engine & Analyze")

# Main Analysis Logic
if analyze_btn:
    with st.spinner("Ingesting Data & Building Vector Store..."):
        try:
            engine = DealEngine()
            urls = url_input.split('\n') if url_input else []
            num_chunks = engine.ingest_data(pdf_files=uploaded_files, urls=urls)
            
            if num_chunks == 0:
                st.error("No text extracted. Please check your files or URLs.")
            else:
                st.success(f"Processed {num_chunks} text chunks into RAG Vector DB.")

                col1, col2 = st.columns([1, 1])

                # --- LEFT COLUMN: SCORING ---
                with col1:
                    st.subheader("Investment Scoring Model")
                    with st.spinner("Calculating Scores..."):
                        scores = engine.generate_scoring_analysis()
                        
                    if scores and "error" not in scores:
                        final_score = scores.get('final_weighted_score', 0)
                        
                        # --- NEW CHECK: If score is 0, it means data wasn't found ---
                        if final_score == 0:
                            st.metric(label="💰 Final Deal Score", value="0.0/100")
                            st.warning("⚠️ Insufficient Data Detected")
                            st.info(
                                "The AI could not find relevant investment data (Team, Financials, Traction) in the provided links or PDF. "
                                "\n\n**Tip:** Try uploading a Pitch Deck PDF or using a direct 'About' page URL to get a better score."
                            )
                        else:
                            # --- Standard Display for Valid Scores ---
                            st.metric(label="💰 Final Deal Score", value=f"{final_score}/100")
                            
                            if final_score > 75:
                                st.success("Recommendation: Strong Buy Signal")
                            elif final_score > 50:
                                st.warning("Recommendation: Watch / Diligence Required")
                            else:
                                st.error("Recommendation: Avoid")
                            
                            # Helper to handle potential string/float mismatches
                            def safe_score(val): 
                                try: return float(val)/100 
                                except: return 0.0

                            st.progress(safe_score(scores.get('team_score')), text=f"Team Strength (25%): {scores.get('team_score', 0)}")
                            st.caption(scores.get('team_reasoning', ''))
                            
                            st.progress(safe_score(scores.get('market_score')), text=f"Market Size (20%): {scores.get('market_score', 0)}")
                            st.caption(scores.get('market_reasoning', ''))
                            
                            st.progress(safe_score(scores.get('traction_score')), text=f"Traction (20%): {scores.get('traction_score', 0)}")
                            st.caption(scores.get('traction_reasoning', ''))
                            
                            st.progress(safe_score(scores.get('product_score')), text=f"Product Differentiation (20%): {scores.get('product_score', 0)}")
                            st.caption(scores.get('product_reasoning', ''))
                            
                            st.progress(safe_score(scores.get('financial_score')), text=f"Financial Health (15%): {scores.get('financial_score', 0)}")
                            st.caption(scores.get('financial_reasoning', ''))
                    else:
                        st.error(f"Error generating scores: {scores.get('error') if scores else 'Unknown error'}")

                # --- RIGHT COLUMN: MEMO & SWOT ---
                with col2:
                    st.subheader("Automated Investment Memo")
                    with st.spinner("Drafting Memo..."):
                        memo = engine.generate_investment_memo()
                        st.markdown(memo)
                    
                    st.divider()
                    
                    st.subheader("Strategic Insights (SWOT)")
                    with st.spinner("Generating SWOT..."):
                        swot = engine.generate_swot()
                        st.info(swot)
        except Exception as e:
            st.error(f"An error occurred: {e}")