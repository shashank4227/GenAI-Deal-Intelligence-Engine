from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch

def create_pitch_deck(filename):
    c = canvas.Canvas(filename, pagesize=letter)
    width, height = letter

    # --- SLIDE 1: Title Slide ---
    c.setFont("Helvetica-Bold", 30)
    c.drawCentredString(width / 2, height / 2 + 50, "NexusAI")
    c.setFont("Helvetica", 14)
    c.drawCentredString(width / 2, height / 2, "Next-Gen Financial Modeling with Liquid Neural Networks")
    c.drawCentredString(width / 2, height / 2 - 30, "Seed Round Pitch Deck - December 2025")
    c.showPage()

    # --- SLIDE 2: Team (Strong) ---
    c.setFont("Helvetica-Bold", 24)
    c.drawString(1 * inch, height - 1.5 * inch, "The Team")
    
    c.setFont("Helvetica", 14)
    text = c.beginText(1 * inch, height - 2.5 * inch)
    text.setLeading(18)
    text.textLines('''
    Founder & CEO: Sarah Jin
    - Ex-Google DeepMind Senior Researcher.
    - PhD in Artificial Intelligence from Stanford University.
    - Previously sold 2 AI startups for $50M+.

    CTO: Mark Desouza
    - Ex-Stripe Principal Architect.
    - 15 years experience in Fintech infrastructure.
    - Led a team of 50+ engineers at Series D scale.
    ''')
    c.drawText(text)
    c.showPage()

    # --- SLIDE 3: Market Opportunity (Big) ---
    c.setFont("Helvetica-Bold", 24)
    c.drawString(1 * inch, height - 1.5 * inch, "Market Opportunity")
    
    c.setFont("Helvetica", 14)
    text = c.beginText(1 * inch, height - 2.5 * inch)
    text.setLeading(18)
    text.textLines('''
    Problem:
    Current financial modeling tools are manual, slow, and error-prone.
    
    Total Addressable Market (TAM):
    - $50 Billion global market for Enterprise Financial Software.
    - Growing at 25% CAGR year-over-year.
    
    Target Audience:
    - Investment Banks, Hedge Funds, and Fortune 500 CFOs.
    ''')
    c.drawText(text)
    c.showPage()

    # --- SLIDE 4: Product & Tech (Unique) ---
    c.setFont("Helvetica-Bold", 24)
    c.drawString(1 * inch, height - 1.5 * inch, "Product & Technology")
    
    c.setFont("Helvetica", 14)
    text = c.beginText(1 * inch, height - 2.5 * inch)
    text.setLeading(18)
    text.textLines('''
    Core Technology:
    - Proprietary "Liquid Neural Networks" that adapt in real-time.
    - 2x faster than GPT-4 for numerical reasoning.
    
    IP & Moat:
    - 3 Patents pending in US and EU.
    - Exclusive data partnerships with major stock exchanges.
    
    Status:
    - Product is Live (Beta).
    ''')
    c.drawText(text)
    c.showPage()

    # --- SLIDE 5: Traction (Growing) ---
    c.setFont("Helvetica-Bold", 24)
    c.drawString(1 * inch, height - 1.5 * inch, "Traction & Metrics")
    
    c.setFont("Helvetica", 14)
    text = c.beginText(1 * inch, height - 2.5 * inch)
    text.setLeading(18)
    text.textLines('''
    Revenue:
    - $2M Annual Recurring Revenue (ARR).
    - Growing 15% Month-over-Month (MoM).
    
    Customers:
    - 50+ Enterprise customers signed.
    - Clients include Netflix, Ford, and Goldman Sachs.
    
    Pipeline:
    - $5M in qualified sales pipeline for Q1 2026.
    ''')
    c.drawText(text)
    c.showPage()

    # --- SLIDE 6: Financials (Healthy) ---
    c.setFont("Helvetica-Bold", 24)
    c.drawString(1 * inch, height - 1.5 * inch, "Financial Overview")
    
    c.setFont("Helvetica", 14)
    text = c.beginText(1 * inch, height - 2.5 * inch)
    text.setLeading(18)
    text.textLines('''
    Unit Economics:
    - Gross Margin: 85% (Software margins).
    - LTV/CAC Ratio: 5.2x.
    
    Runway:
    - Monthly Burn: $50,000.
    - Current Cash in Bank: $1.2M.
    - 24 Months of Runway remaining.
    
    Ask:
    - Raising $4M Seed Round to scale sales team.
    ''')
    c.drawText(text)
    c.showPage()

    c.save()
    print(f"Success! {filename} created.")

if __name__ == "__main__":
    create_pitch_deck("NexusAI_Pitch_Deck.pdf")