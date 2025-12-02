import os
import json
from langchain_community.document_loaders import PyPDFLoader, WebBaseLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_groq import ChatGroq
from langchain_huggingface import HuggingFaceEmbeddings
from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

class DealEngine:
    def __init__(self):
        # Initialize LLM (Updated to latest supported model)
        # Note: Requires GROQ_API_KEY
        self.llm = ChatGroq(
            model_name="llama-3.3-70b-versatile",  # <--- CHANGED THIS LINE
            temperature=0
        )
        
        # Initialize Embeddings (HuggingFace - Local & Free)
        print("Loading embeddings model (this may take a moment first time)...")
        self.embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
        
        self.vector_store = None
        self.retriever = None

    def ingest_data(self, pdf_files=None, urls=None):
        documents = []
        
        # 1. Process PDFs
        if pdf_files:
            for pdf in pdf_files:
                # Handle Streamlit UploadedFile object
                with open(pdf.name, "wb") as f:
                    f.write(pdf.getbuffer())
                loader = PyPDFLoader(pdf.name)
                documents.extend(loader.load())
                # Clean up temp file
                try:
                    os.remove(pdf.name)
                except:
                    pass
        
        # 2. Process URLs
        if urls:
            for url in urls:
                if url.strip():
                    try:
                        loader = WebBaseLoader(url.strip())
                        documents.extend(loader.load())
                    except Exception as e:
                        print(f"Error loading URL {url}: {e}")

        if not documents:
            return 0

        # Split text
        text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
        texts = text_splitter.split_documents(documents)

        # Create Vector DB
        self.vector_store = FAISS.from_documents(texts, self.embeddings)
        self.retriever = self.vector_store.as_retriever()
        
        return len(texts)

    def generate_scoring_analysis(self):
        if not self.retriever:
            return None

        prompt_template = """
        You are an Investment Analyst AI. Analyze the retrieved context about the company.
        
        Evaluate the company on the following 5 metrics (0-100 scale) based on the evidence:
        1. Team Strength (Founder experience, domain expertise) - Weight 25%
        2. Market Size (TAM, CAGR, Competition) - Weight 20%
        3. Traction (Revenue, user base, growth) - Weight 20%
        4. Product Differentiation (Moat, IP, Tech advantage) - Weight 20%
        5. Financial Health (Burn rate, margins, runway) - Weight 15%

        Return the output purely as a valid JSON object with keys: 
        "team_score", "market_score", "traction_score", "product_score", "financial_score", 
        "team_reasoning", "market_reasoning", "traction_reasoning", "product_reasoning", "financial_reasoning".
        
        IMPORTANT: Return ONLY the JSON object. Do not include markdown formatting like ```json.
        
        Context:
        {context}
        """
        
        qa_chain = RetrievalQA.from_chain_type(
            llm=self.llm,
            chain_type="stuff",
            retriever=self.retriever,
            chain_type_kwargs={"prompt": PromptTemplate(template=prompt_template, input_variables=["context"])}
        )

        response = qa_chain.invoke("Generate investment scores.")
        try:
            result_text = response['result'].strip()
            # Clean potential markdown
            if result_text.startswith("```json"):
                result_text = result_text[7:]
            if result_text.startswith("```"):
                result_text = result_text[3:]
            if result_text.endswith("```"):
                result_text = result_text[:-3]
                
            data = json.loads(result_text)
            
            weighted_score = (
                (data.get('team_score', 0) * 0.25) +
                (data.get('market_score', 0) * 0.20) +
                (data.get('traction_score', 0) * 0.20) +
                (data.get('product_score', 0) * 0.20) +
                (data.get('financial_score', 0) * 0.15)
            )
            data['final_weighted_score'] = round(weighted_score, 2)
            return data
        except Exception as e:
            return {"error": str(e), "raw_response": response['result']}

    def generate_investment_memo(self):
        if not self.retriever:
            return "No data available."

        prompt_template = """
        Write a professional Investment Memo for this company.
        Include the following sections:
        1. Company Overview
        2. Market Opportunity
        3. Product & Technology Assessment
        4. Financial Summary
        5. Key Risks and Opportunities
        6. Investment Recommendation (Buy / Watch / Avoid)
        
        Context:
        {context}
        """
        
        qa_chain = RetrievalQA.from_chain_type(
            llm=self.llm,
            chain_type="stuff",
            retriever=self.retriever,
            chain_type_kwargs={"prompt": PromptTemplate(template=prompt_template, input_variables=["context"])}
        )

        return qa_chain.invoke("Generate investment memo.")['result']

    def generate_swot(self):
        if not self.retriever:
            return "No data available."
            
        qa_chain = RetrievalQA.from_chain_type(
            llm=self.llm,
            chain_type="stuff",
            retriever=self.retriever
        )
        return qa_chain.invoke("Generate a detailed SWOT analysis for this company.")['result']