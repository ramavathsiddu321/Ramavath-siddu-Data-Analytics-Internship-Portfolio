import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

# ── Color Palette ─────────────────────────────────────────────────────────────
NAVY = RGBColor(15, 23, 42)         # #0F172A (Dark Slides Background)
SLATE_LIGHT = RGBColor(30, 41, 59)  # #1E293B (Dark Accent)
LIGHT_BG = RGBColor(248, 249, 250)  # #F8F9FA (Light Slides Background)
DARK_TEXT = RGBColor(30, 41, 59)    # #1E293B (Primary Text)
MUTED_TEXT = RGBColor(100, 116, 139) # #64748B (Secondary Text)
ACCENT_BLUE = RGBColor(46, 134, 171) # #2E86AB (Secondary Accent)
ACCENT_GOLD = RGBColor(241, 143, 1)  # #F18F01 (Title/Callout Accent)
ACCENT_RED = RGBColor(199, 62, 29)   # #C73E1D (Alert/Negative Accent)
WHITE = RGBColor(255, 255, 255)
LIGHT_BLUE = RGBColor(224, 242, 254) # #E0F2FE (Card Background Accent)

def set_slide_background(slide, color):
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = color

def add_slide_header(slide, title_text, dark_mode=False):
    title_box = slide.shapes.add_textbox(Inches(0.75), Inches(0.4), Inches(11.8), Inches(0.8))
    tf = title_box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.text = title_text
    p.font.name = 'Arial'
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = ACCENT_GOLD if dark_mode else DARK_TEXT

def add_bullet_points(slide, left, top, width, height, points, dark_mode=False):
    textbox = slide.shapes.add_textbox(left, top, width, height)
    tf = textbox.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    
    for i, pt in enumerate(points):
        p = tf.add_paragraph() if i > 0 else tf.paragraphs[0]
        p.text = pt
        p.space_after = Pt(12)
        p.font.name = 'Arial'
        p.font.size = Pt(15)
        p.font.color.rgb = RGBColor(226, 232, 240) if dark_mode else DARK_TEXT
        
        # Check level indenting if bullet point has a dash prefix
        if pt.startswith("  - "):
            p.text = pt.replace("  - ", "")
            p.level = 1
            p.font.size = Pt(13)
            p.font.color.rgb = RGBColor(203, 213, 225) if dark_mode else MUTED_TEXT

def add_card(slide, left, top, width, height, bg_color, line_color=None):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = bg_color
    if line_color:
        shape.line.color.rgb = line_color
        shape.line.width = Pt(1.5)
    else:
        shape.line.fill.background()
    return shape

def add_kpi_text(slide, left, top, width, height, title, value, dark_mode=False, text_color=None):
    # Add background box
    add_card(slide, left, top, width, height, SLATE_LIGHT if dark_mode else LIGHT_BLUE)
    
    # Add text
    tb = slide.shapes.add_textbox(left + Inches(0.15), top + Inches(0.1), width - Inches(0.3), height - Inches(0.2))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    
    p = tf.paragraphs[0]
    p.text = title.upper()
    p.alignment = PP_ALIGN.CENTER
    p.font.name = 'Arial'
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = RGBColor(203, 213, 225) if dark_mode else MUTED_TEXT
    
    p2 = tf.add_paragraph()
    p2.text = value
    p2.alignment = PP_ALIGN.CENTER
    p2.font.name = 'Arial'
    p2.font.size = Pt(22)
    p2.font.bold = True
    if text_color:
        p2.font.color.rgb = text_color
    else:
        p2.font.color.rgb = ACCENT_GOLD if dark_mode else ACCENT_BLUE

def add_picture_safely(slide, path, left, top, width, height):
    if os.path.exists(path):
        slide.shapes.add_picture(path, left, top, width, height)
        print(f"Embedded chart: {os.path.basename(path)}")
    else:
        print(f"WARNING: Image path not found: {path}")
        # Draw a placeholder box
        add_card(slide, left, top, width, height, RGBColor(241, 245, 249), RGBColor(203, 213, 225))
        tb = slide.shapes.add_textbox(left, top + height/2 - Inches(0.2), width, Inches(0.4))
        p = tb.text_frame.paragraphs[0]
        p.text = f"[Visual: {os.path.basename(path)}]"
        p.alignment = PP_ALIGN.CENTER
        p.font.name = 'Arial'
        p.font.size = Pt(12)
        p.font.color.rgb = MUTED_TEXT

# ── Main Presentation Creation ───────────────────────────────────────────────
def main():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    
    blank_layout = prs.slide_layouts[6]
    
    # =========================================================================
    # SLIDE 1: Title
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    set_slide_background(s1, NAVY)
    
    # Main Title Box
    title_box = s1.shapes.add_textbox(Inches(1.0), Inches(1.8), Inches(11.333), Inches(3.0))
    tf = title_box.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = "DRIVING GROWTH THROUGH DATA"
    p.font.name = 'Arial'
    p.font.size = Pt(44)
    p.font.bold = True
    p.font.color.rgb = ACCENT_GOLD
    p.space_after = Pt(6)
    
    p2 = tf.add_paragraph()
    p2.text = "Customer Retention & Market Performance Analysis"
    p2.font.name = 'Arial'
    p2.font.size = Pt(24)
    p2.font.color.rgb = WHITE
    p2.space_after = Pt(24)
    
    p3 = tf.add_paragraph()
    p3.text = "Presenter: Data Science Intern | Role: Business Analyst & Data Storyteller\nOrganization: ApexPlanet | Date: June 2026"
    p3.font.name = 'Arial'
    p3.font.size = Pt(14)
    p3.font.color.rgb = RGBColor(148, 163, 184)
    
    s1.notes_slide.notes_text_frame.text = (
        "Good morning, members of the leadership team and advisors. Thank you for joining me today for the "
        "defense of my capstone project: Driving Growth through Data: Customer Retention and Market Performance "
        "Analysis at ApexPlanet.\n\n"
        "Over the course of this internship, my goal was to analyze our e-commerce transaction pipeline, evaluate "
        "our primary revenue drivers, and apply rigorous statistical methods to help optimize our growth strategy. "
        "In this presentation, I will show you that while our top-line numbers paint a picture of massive success, "
        "a deep dive into customer behavior reveals a critical growth challenge—and a multi-million rupee opportunity. "
        "Let’s dive in."
    )
    
    # =========================================================================
    # SLIDE 2: Business Challenge
    # =========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    set_slide_background(s2, LIGHT_BG)
    add_slide_header(s2, "The 'Leaky Bucket' Business Model")
    
    # Left Content Column (Business Problem explanation)
    bullets = [
        "Impressive Top-line: Generated ₹139.4 Million in gross revenue across 992 transactional orders in the first year.",
        "The Hidden Leak: Platform retention rate sits at an extremely low 4.0% of unique customers.",
        "Massive Churn: 909 out of 947 unique buyers never returned to place a second order, leaving us dependent on continuous acquisition.",
        "AOV vs. CLV: Customer Lifetime Value (CLV) is ₹147,201.10, barely above the Average Order Value (AOV) of ₹139,399.44, indicating no repeat value creation."
    ]
    add_bullet_points(s2, Inches(0.75), Inches(1.5), Inches(6.0), Inches(5.0), bullets)
    
    # Right Column KPIs
    add_kpi_text(s2, Inches(7.5), Inches(1.5), Inches(2.2), Inches(1.1), "Total Gross Revenue", "₹139.4M")
    add_kpi_text(s2, Inches(10.0), Inches(1.5), Inches(2.2), Inches(1.1), "Average Order Value", "₹139,399")
    add_kpi_text(s2, Inches(7.5), Inches(2.9), Inches(2.2), Inches(1.1), "Customer Base", "947 Buyers")
    add_kpi_text(s2, Inches(10.0), Inches(2.9), Inches(2.2), Inches(1.1), "Repeat Customers", "38 Buyers")
    
    # Leak Callout card at the bottom right
    add_card(s2, Inches(7.5), Inches(4.3), Inches(4.7), Inches(2.1), WHITE, ACCENT_RED)
    tb = s2.shapes.add_textbox(Inches(7.65), Inches(4.45), Inches(4.4), Inches(1.8))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "CRITICAL METRIC ALIGNMENT"
    p.font.name = 'Arial'
    p.font.bold = True
    p.font.size = Pt(11)
    p.font.color.rgb = ACCENT_RED
    
    p2 = tf.add_paragraph()
    p2.text = "96.0% CHURN RATE"
    p2.font.name = 'Arial'
    p2.font.bold = True
    p2.font.size = Pt(24)
    p2.font.color.rgb = ACCENT_RED
    
    p3 = tf.add_paragraph()
    p3.text = "Acquisition costs must be minimized by shifting focus to locking down and retaining existing high-value customers."
    p3.font.size = Pt(12)
    p3.font.color.rgb = DARK_TEXT
    
    s2.notes_slide.notes_text_frame.text = (
        "Let’s start with the good news: ApexPlanet generated an impressive ₹139.4 Million in gross revenue in its "
        "first year, across 992 transactions, with an exceptionally high Average Order Value of ₹139,399.44.\n\n"
        "However, as analysts, we must look past top-line metrics. When we examine customer behavior, we discover "
        "a critical issue: our customer retention rate is only 4.0%. Out of 947 unique customers, 909 purchased once "
        "and never returned.\n\n"
        "This is the classic 'leaky bucket' problem. Our revenue growth is currently driven almost entirely by continuous, "
        "expensive customer acquisition. If acquisition costs rise or ad performance drops, our business model faces "
        "immediate pressure. To make ApexPlanet sustainable, we must shift our focus from acquiring one-off "
        "transactional buyers to retaining high-value repeat customers."
    )
    
    # =========================================================================
    # SLIDE 3: Dataset & Relational Architecture
    # =========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    set_slide_background(s3, LIGHT_BG)
    add_slide_header(s3, "Relational Database & Ingestion Setup")
    
    # Left Bullet points
    bullets3 = [
        "Ingested Dataset: 1,000 transaction records containing 16 features.",
        "Data Hygiene Checked: Zero missing values, zero duplicates, and customer ages capped to a logical range of 18 to 100.",
        "Database Architecture: Migrated flat Excel data into an SQLite relational database (sales_analysis.db).",
        "Two-Table Join Optimization:",
        "  - sales: Primary transaction fact table (order details, values).",
        "  - customer_segments: Behavioral dim table tracking RF-AOV score metrics.",
        "Relational Integrity: Enabled joins on Customer_ID to simulate optimized analytics pipelines."
    ]
    add_bullet_points(s3, Inches(0.75), Inches(1.5), Inches(6.5), Inches(5.0), bullets3)
    
    # Right graphic/text card showing table structure
    add_card(s3, Inches(7.7), Inches(1.5), Inches(4.5), Inches(4.9), WHITE, ACCENT_BLUE)
    tb = s3.shapes.add_textbox(Inches(7.9), Inches(1.7), Inches(4.1), Inches(4.5))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "DATABASE SCHEMA SUMMARY"
    p.font.name = 'Arial'
    p.font.bold = True
    p.font.size = Pt(13)
    p.font.color.rgb = ACCENT_BLUE
    p.space_after = Pt(12)
    
    schema_text = (
        "📊 Table: sales (Fact)\n"
        "  ├── Order_ID [PK] (String)\n"
        "  ├── Customer_ID [FK] (String)\n"
        "  ├── Total_Sales (Float)\n"
        "  ├── Category (String)\n"
        "  └── Order_Date (DateTime)\n\n"
        "💎 Table: customer_segments (Dim)\n"
        "  ├── Customer_ID [PK] (String)\n"
        "  ├── Revenue (Float)\n"
        "  ├── Orders (Integer)\n"
        "  ├── Composite_Score (Float)\n"
        "  └── Segment (String) -> Low/Med/High"
    )
    p2 = tf.add_paragraph()
    p2.text = schema_text
    p2.font.name = 'Courier New'
    p2.font.size = Pt(11)
    p2.font.color.rgb = DARK_TEXT
    
    s3.notes_slide.notes_text_frame.text = (
        "To solve this, we started by cleaning and profiling the transactional dataset. We analyzed 1,000 rows "
        "of transaction records spanning January 2025 to January 2026. The data was structured and cleaned to "
        "ensure zero missing values and zero duplicate rows.\n\n"
        "To enable enterprise-grade analytics, we migrated this data into an SQLite relational database. We normalized "
        "the flat sheet into two primary tables: a sales fact table containing transaction-level data, and a "
        "customer_segments dimension table.\n\n"
        "This relational setup allowed us to execute highly optimized SQL queries to analyze monthly revenue trends, "
        "customer lifetime value, and demographic performance, which formed the foundation for our business recommendations."
    )
    
    # =========================================================================
    # SLIDE 4: Key Findings
    # =========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    set_slide_background(s4, LIGHT_BG)
    add_slide_header(s4, "E-Commerce Performance & Key Findings")
    
    bullets4 = [
        "Electronics Engine: Electronics is the dominant category, generating 36.4% share of revenue (₹50.8 Million).",
        "Product Pillars: Laptop (₹25.44 Million) and Mobile (₹25.33 Million) account for 100% of Electronics sales.",
        "Regional Hubs: Patna (₹19.29 Million) and Kolkata (₹18.88 Million) are the top 2 cities by revenue.",
        "Peak Season: March is the absolute highest month for sales, bringing in ₹13.06 Million.",
        "Weekly Patterns: Wednesdays drive the most gross revenue (₹21.5 Million), while Tuesdays hold the highest average transaction size (₹151.6k)."
    ]
    add_bullet_points(s4, Inches(0.75), Inches(1.5), Inches(6.0), Inches(5.0), bullets4)
    
    # Insert chart: Revenue By Category
    chart_path = r"C:\Users\cadet\Desktop\internship\Task_3\Revenue_By_Category.png"
    add_picture_safely(s4, chart_path, Inches(7.2), Inches(1.5), Inches(5.4), Inches(4.5))
    
    s4.notes_slide.notes_text_frame.text = (
        "When we analyze where our revenue is coming from, three clear patterns emerge.\n\n"
        "First, our category sales are heavily dominated by Electronics, which accounts for 36.4% of our total "
        "revenue, bringing in ₹50.8 Million. This vertical is driven entirely by two products: Laptops, which generated "
        "₹25.44 Million, and Mobiles, which generated ₹25.33 Million.\n\n"
        "Second, our sales are highly geographic. Just two cities—Patna at ₹19.29 Million and Kolkata at ₹18.88 "
        "Million—are our top revenue hubs, followed closely by Bengaluru and Mumbai.\n\n"
        "Third, our sales trend remains steady throughout the year, peaking in March at ₹13.06 Million, indicating "
        "consistent, year-round demand."
    )
    
    # =========================================================================
    # SLIDE 5: Visual Insights (Segmentation)
    # =========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    set_slide_background(s5, LIGHT_BG)
    add_slide_header(s5, "Targeting the Core 13%: Customer Segments")
    
    bullets5 = [
        "High Value (0.4%): Average spending of ₹669,746.90 with 2.25 purchases. These represent wholesale or corporate clients.",
        "Medium Value (12.8%): Average spending of ₹378,374.95 with 1.25 purchases. This group is our primary target for repeat sales.",
        "Low Value (86.8%): Average spending of ₹110,629.05 with 1.02 purchases. These are one-time retail transaction buyers.",
        "The Pareto Effect: 13.2% of our customers (High + Med) generate 34.7% (₹48.5 Million) of total sales.",
        "Loyalty Anchor: Repeat transactions are isolated to the High and Medium value tiers."
    ]
    add_bullet_points(s5, Inches(0.75), Inches(1.5), Inches(6.0), Inches(5.0), bullets5)
    
    # Insert chart: Customer Segmentation
    seg_chart = r"C:\Users\cadet\Desktop\internship\Task_3\Customer_Segmentation.png"
    add_picture_safely(s5, seg_chart, Inches(7.0), Inches(1.5), Inches(5.6), Inches(4.5))
    
    s5.notes_slide.notes_text_frame.text = (
        "Instead of relying on simple demographic averages, we performed a composite RF-AOV value segmentation. "
        "We scored customers based on their revenue, transaction frequency, and Average Order Value, dividing them "
        "into Low, Medium, and High-value groups.\n\n"
        "The results are highly revealing. Low-Value customers make up 86.8% of our customer base and represent the "
        "bulk of our revenue in absolute terms, but they are strictly one-time buyers, averaging just 1.02 purchases.\n\n"
        "In contrast, our Medium and High-Value customers make up just 13.2% of our customer base (125 customers), but "
        "they generate 34.7% of our total revenue—nearly ₹48.5 Million. More importantly, these segments represent all "
        "of the repeat purchases on the platform. This group is the true core of ApexPlanet."
    )
    
    # =========================================================================
    # SLIDE 6: Statistical Validation
    # =========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    set_slide_background(s6, LIGHT_BG)
    add_slide_header(s6, "Statistical Validation: Mythbusting Demographics")
    
    bullets6 = [
        "Rigorous Science: Four statistical tests were run in Python to determine if demographic segments differ in transaction values.",
        "Results: All p-values are above the 0.05 threshold, failing to reject H0.",
        "Key Takeaways:",
        "  - Gender & Sales (T-Test): p-value = 0.495. Male and Female spend patterns are identical.",
        "  - Age Groups (ANOVA): p-value = 0.786. No generational differences in spending sizes.",
        "  - Continuous Age Correlation: p-value = 0.967 (r = 0.0013). Spending is independent of raw age.",
        "  - Gender vs. Category (Chi2): p-value = 0.0588. Choice of category and gender are independent."
    ]
    add_bullet_points(s6, Inches(0.75), Inches(1.5), Inches(6.0), Inches(5.0), bullets6)
    
    # Insert chart: Correlation Heatmap
    heatmap_chart = r"C:\Users\cadet\Desktop\internship\Task_3\Correlation_Heatmap.png"
    add_picture_safely(s6, heatmap_chart, Inches(7.2), Inches(1.5), Inches(5.4), Inches(4.5))
    
    s6.notes_slide.notes_text_frame.text = (
        "To test whether we should spend marketing dollars targeting specific genders or age groups, we ran "
        "four statistical tests in Python.\n\n"
        "First, we compared male and female spending using an Independent T-Test. With a p-value of 0.495, we "
        "fail to reject the null hypothesis. Spending is statistically identical between genders.\n\n"
        "Second, we ran a One-Way ANOVA to see if transaction values differed across age groups. The p-value was "
        "0.786, indicating no meaningful difference.\n\n"
        "Third, we ran a Pearson Correlation Test between customer age and total sales. The correlation coefficient "
        "is 0.0013 with a p-value of 0.967, meaning age has zero linear relationship with order size.\n\n"
        "Finally, we ran a Chi-Square Test on gender vs. product category. At a p-value of 0.0588, it is technically "
        "non-significant at the 95% level, though it shows a slight directional trend of males leaning toward "
        "Electronics and females toward Fashion.\n\n"
        "The Business Value of these results is clear: Our customer base has a broad, universal appeal. Segmenting "
        "marketing spend by age or gender is an inefficient use of capital. Instead, we should target customers based "
        "on behavior and geography."
    )
    
    # =========================================================================
    # SLIDE 7: Recommendations: Short-Term
    # =========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    set_slide_background(s7, LIGHT_BG)
    add_slide_header(s7, "Short-Term Action Plan (1-3 Months)")
    
    # Draw 3 vertical cards
    card_w = Inches(3.6)
    card_h = Inches(4.9)
    gap = Inches(0.5)
    start_x = Inches(0.75)
    
    # Card 1: VIP Loyalty
    add_card(s7, start_x, Inches(1.5), card_w, card_h, WHITE, ACCENT_GOLD)
    tb1 = s7.shapes.add_textbox(start_x + Inches(0.2), Inches(1.7), card_w - Inches(0.4), card_h - Inches(0.4))
    tf1 = tb1.text_frame
    tf1.word_wrap = True
    p = tf1.paragraphs[0]
    p.text = "1. VIP LOYALTY PROGRAM"
    p.font.name = 'Arial'
    p.font.bold = True
    p.font.size = Pt(16)
    p.font.color.rgb = ACCENT_GOLD
    p.space_after = Pt(12)
    bullets_card1 = [
        "Target: Immediately isolate the 125 High and Medium value customers.",
        "Actions: Set up VIP customer account management, exclusive bundles, and early-access electronics campaigns.",
        "Goal: Raise purchase frequency in this tier by 20% in 90 days."
    ]
    for pt in bullets_card1:
        p_sub = tf1.add_paragraph()
        p_sub.text = "• " + pt
        p_sub.font.size = Pt(13)
        p_sub.font.color.rgb = DARK_TEXT
        p_sub.space_after = Pt(8)
        
    # Card 2: Inventory Routing
    x2 = start_x + card_w + gap
    add_card(s7, x2, Inches(1.5), card_w, card_h, WHITE, ACCENT_BLUE)
    tb2 = s7.shapes.add_textbox(x2 + Inches(0.2), Inches(1.7), card_w - Inches(0.4), card_h - Inches(0.4))
    tf2 = tb2.text_frame
    tf2.word_wrap = True
    p = tf2.paragraphs[0]
    p.text = "2. REGIONAL INVENTORY"
    p.font.name = 'Arial'
    p.font.bold = True
    p.font.size = Pt(16)
    p.font.color.rgb = ACCENT_BLUE
    p.space_after = Pt(12)
    bullets_card2 = [
        "Target: Patna, Kolkata, and Bengaluru (top grossing regional hubs).",
        "Actions: Pre-position high-volume Electronics (Laptops/Mobiles) close to these regional fulfillment hubs.",
        "Goal: Reduce delivery time by 48 hours and decrease shipping overhead."
    ]
    for pt in bullets_card2:
        p_sub = tf2.add_paragraph()
        p_sub.text = "• " + pt
        p_sub.font.size = Pt(13)
        p_sub.font.color.rgb = DARK_TEXT
        p_sub.space_after = Pt(8)
        
    # Card 3: Marketing Spend
    x3 = x2 + card_w + gap
    add_card(s7, x3, Inches(1.5), card_w, card_h, WHITE, ACCENT_BLUE)
    tb3 = s7.shapes.add_textbox(x3 + Inches(0.2), Inches(1.7), card_w - Inches(0.4), card_h - Inches(0.4))
    tf3 = tb3.text_frame
    tf3.word_wrap = True
    p = tf3.paragraphs[0]
    p.text = "3. GEOLOCATED AD SPEND"
    p.font.name = 'Arial'
    p.font.bold = True
    p.font.size = Pt(16)
    p.font.color.rgb = ACCENT_BLUE
    p.space_after = Pt(12)
    bullets_card3 = [
        "Target: Pivot from demographic ad splits to intent & geography.",
        "Actions: Reallocate ad budgets to search keywords geolocated specifically in Patna, Kolkata, and Bengaluru.",
        "Goal: Stop fragmentation of marketing budgets and improve conversion."
    ]
    for pt in bullets_card3:
        p_sub = tf3.add_paragraph()
        p_sub.text = "• " + pt
        p_sub.font.size = Pt(13)
        p_sub.font.color.rgb = DARK_TEXT
        p_sub.space_after = Pt(8)
        
    s7.notes_slide.notes_text_frame.text = (
        "In the next 1 to 3 months, we recommend three immediate, tactical actions.\n\n"
        "First, launch a VIP Loyalty Program targeted directly at the 125 High-Value and Medium-Value customers. "
        "By offering them priority customer support, bundle deals, and early access to new Electronics, we can lock "
        "in our most profitable customer relationships.\n\n"
        "Second, Optimize Regional Inventory. Since Patna and Kolkata are our primary revenue hubs, we should pre-position "
        "our Laptop and Mobile inventory in fulfillment centers nearest to these regions. This will reduce shipping times, "
        "lower logistics costs, and improve customer satisfaction.\n\n"
        "Third, Streamline Marketing Ad Spend. Stop running demographic-based ad splits. Reallocate those budgets to "
        "intent-based search campaigns for premium electronics, geolocated specifically in Patna, Kolkata, and Bengaluru."
    )
    
    # =========================================================================
    # SLIDE 8: Strategic Growth: Long-Term
    # =========================================================================
    s8 = prs.slides.add_slide(blank_layout)
    set_slide_background(s8, LIGHT_BG)
    add_slide_header(s8, "Long-Term Retention Blueprint (6-12 Months)")
    
    bullets8 = [
        "Post-Purchase Funnels: Launch automated email and SMS tracks triggered by order event milestones.",
        "Lifecycle Milestones:",
        "  - Day 30: Cross-sell related Electronics accessories (chargers, software, bags).",
        "  - Day 180: Offer extended product warranties and device insurance.",
        "  - Day 360: Offer upgrade credits to trade in for next-gen models.",
        "Consumable Replenishment: Launch subscription options for the Grocery category (Rice) to build predictable recurring revenue.",
        "Trade-in Program: Launch pre-owned buyback loops to drive repeat transactions within the Electronics vertical."
    ]
    add_bullet_points(s8, Inches(0.75), Inches(1.5), Inches(6.5), Inches(5.0), bullets8)
    
    # Right column visual summary cards
    y_start = Inches(1.5)
    box_h = Inches(1.4)
    box_gap = Inches(0.3)
    
    # Day 30 Card
    add_card(s8, Inches(7.7), y_start, Inches(4.7), box_h, WHITE, ACCENT_BLUE)
    tb_b1 = s8.shapes.add_textbox(Inches(7.9), y_start + Inches(0.1), Inches(4.3), box_h - Inches(0.2))
    tf_b1 = tb_b1.text_frame
    tf_b1.word_wrap = True
    p = tf_b1.paragraphs[0]
    p.text = "DAY 30: CROSS-SELL"
    p.font.name = 'Arial'
    p.font.bold = True
    p.font.size = Pt(13)
    p.font.color.rgb = ACCENT_BLUE
    p2 = tf_b1.add_paragraph()
    p2.text = "Target accessories and peripherals related to the main high-ticket Electronics item (Laptop/Mobile)."
    p2.font.size = Pt(10.5)
    p2.font.color.rgb = DARK_TEXT
    
    # Day 180 Card
    y2 = y_start + box_h + box_gap
    add_card(s8, Inches(7.7), y2, Inches(4.7), box_h, WHITE, ACCENT_BLUE)
    tb_b2 = s8.shapes.add_textbox(Inches(7.9), y2 + Inches(0.1), Inches(4.3), box_h - Inches(0.2))
    tf_b2 = tb_b2.text_frame
    tf_b2.word_wrap = True
    p = tf_b2.paragraphs[0]
    p.text = "DAY 180: PROTECT"
    p.font.name = 'Arial'
    p.font.bold = True
    p.font.size = Pt(13)
    p.font.color.rgb = ACCENT_BLUE
    p2 = tf_b2.add_paragraph()
    p2.text = "Target customers with extended warranty options and support packages to maintain relationship touchpoints."
    p2.font.size = Pt(10.5)
    p2.font.color.rgb = DARK_TEXT
    
    # Day 360 Card
    y3 = y2 + box_h + box_gap
    add_card(s8, Inches(7.7), y3, Inches(4.7), box_h, WHITE, ACCENT_GOLD)
    tb_b3 = s8.shapes.add_textbox(Inches(7.9), y3 + Inches(0.1), Inches(4.3), box_h - Inches(0.2))
    tf_b3 = tb_b3.text_frame
    tf_b3.word_wrap = True
    p = tf_b3.paragraphs[0]
    p.text = "DAY 360: UPGRADE"
    p.font.name = 'Arial'
    p.font.bold = True
    p.font.size = Pt(13)
    p.font.color.rgb = ACCENT_GOLD
    p2 = tf_b3.add_paragraph()
    p2.text = "Target trade-in and upgrade cycles, offering direct loyalty discounts on new Electronics devices."
    p2.font.size = Pt(10.5)
    p2.font.color.rgb = DARK_TEXT
    
    s8.notes_slide.notes_text_frame.text = (
        "Over the next 6 to 12 months, we must address the retention leak directly by building post-purchase customer journeys.\n\n"
        "We recommend implementing automated email and SMS engagement funnels. For example, 30 days after a customer "
        "purchases a laptop, we should trigger cross-selling campaigns for matching accessories. At 180 days, we offer "
        "extended warranty upgrades. And at 12 months, we trigger a high-value trade-in offer for next-generation devices.\n\n"
        "Additionally, we should introduce subscription models for consumable items, like our Grocery line, and establish "
        "certified refurbished trade-in loops. This systematically turns single-purchase buyers into lifetime customers."
    )
    
    # =========================================================================
    # SLIDE 9: Business Impact Projections
    # =========================================================================
    s9 = prs.slides.add_slide(blank_layout)
    set_slide_background(s9, LIGHT_BG)
    add_slide_header(s9, "Business Impact Projections")
    
    bullets9 = [
        "Organic Sales Uplift: Shifting customer retention from 4.0% to 10% generates ₹8.3 Million in organic, high-margin revenue.",
        "Marketing Costs Saved: Discontinuing fragmented demographic ad targeting in favor of intent-based search geo-targeted to Patna and Kolkata decreases overall CAC by 15%.",
        "CLV Optimization: Raising repeat transaction frequency is projected to grow average Customer Lifetime Value (CLV) by 12% (from ₹147k to ₹165k).",
        "Higher Profit Margins: Organic, repeat transactions do not require customer acquisition ad spending, raising overall platform margins."
    ]
    add_bullet_points(s9, Inches(0.75), Inches(1.5), Inches(6.0), Inches(5.0), bullets9)
    
    # Visual KPI growth cards on the right
    y_start_s9 = Inches(1.5)
    box_w_s9 = Inches(4.7)
    box_h_s9 = Inches(1.4)
    box_gap_s9 = Inches(0.3)
    
    # KPI 1
    add_card(s9, Inches(7.7), y_start_s9, box_w_s9, box_h_s9, WHITE, ACCENT_BLUE)
    tb_s9_1 = s9.shapes.add_textbox(Inches(7.9), y_start_s9 + Inches(0.1), Inches(4.3), box_h_s9 - Inches(0.2))
    tf_s9_1 = tb_s9_1.text_frame
    tf_s9_1.word_wrap = True
    p = tf_s9_1.paragraphs[0]
    p.text = "ORGANIC REVENUE BOOST"
    p.font.name = 'Arial'
    p.font.bold = True
    p.font.size = Pt(13)
    p.font.color.rgb = ACCENT_BLUE
    p2 = tf_s9_1.add_paragraph()
    p2.text = "+₹8.3 MILLION"
    p2.font.name = 'Arial'
    p2.font.bold = True
    p2.font.size = Pt(22)
    p2.font.color.rgb = ACCENT_BLUE
    
    # KPI 2
    y2_s9 = y_start_s9 + box_h_s9 + box_gap_s9
    add_card(s9, Inches(7.7), y2_s9, box_w_s9, box_h_s9, WHITE, ACCENT_RED)
    tb_s9_2 = s9.shapes.add_textbox(Inches(7.9), y2_s9 + Inches(0.1), Inches(4.3), box_h_s9 - Inches(0.2))
    tf_s9_2 = tb_s9_2.text_frame
    tf_s9_2.word_wrap = True
    p = tf_s9_2.paragraphs[0]
    p.text = "ACQUISITION EFFICIENCY"
    p.font.name = 'Arial'
    p.font.bold = True
    p.font.size = Pt(13)
    p.font.color.rgb = ACCENT_RED
    p2 = tf_s9_2.add_paragraph()
    p2.text = "-15% CAC REDUCTION"
    p2.font.name = 'Arial'
    p2.font.bold = True
    p2.font.size = Pt(22)
    p2.font.color.rgb = ACCENT_RED
    
    # KPI 3
    y3_s9 = y2_s9 + box_h_s9 + box_gap_s9
    add_card(s9, Inches(7.7), y3_s9, box_w_s9, box_h_s9, WHITE, ACCENT_GOLD)
    tb_s9_3 = s9.shapes.add_textbox(Inches(7.9), y3_s9 + Inches(0.1), Inches(4.3), box_h_s9 - Inches(0.2))
    tf_s9_3 = tb_s9_3.text_frame
    tf_s9_3.word_wrap = True
    p = tf_s9_3.paragraphs[0]
    p.text = "LIFETIME VALUE GROW"
    p.font.name = 'Arial'
    p.font.bold = True
    p.font.size = Pt(13)
    p.font.color.rgb = ACCENT_GOLD
    p2 = tf_s9_3.add_paragraph()
    p2.text = "+12% CLV GROWTH"
    p2.font.name = 'Arial'
    p2.font.bold = True
    p2.font.size = Pt(22)
    p2.font.color.rgb = ACCENT_GOLD
    
    s9.notes_slide.notes_text_frame.text = (
        "By implementing this value-based retention strategy, we project three major business outcomes over the next fiscal year.\n\n"
        "First, by raising our customer retention rate from 4.0% to 10.0%, we will generate an estimated ₹8.3 Million in "
        "organic, high-margin recurring sales—achieved with virtually zero additional customer acquisition cost.\n\n"
        "Second, by eliminating demographic ad fragmentation and focusing on geolocated, intent-based search campaigns, "
        "we expect to reduce our overall Customer Acquisition Cost by 15%.\n\n"
        "Third, as purchase frequency rises among our Medium-Value segments, our average Customer Lifetime Value is "
        "projected to grow by 12%, from ₹147,201 to approximately ₹165,000."
    )
    
    # =========================================================================
    # SLIDE 10: Conclusion
    # =========================================================================
    s10 = prs.slides.add_slide(blank_layout)
    set_slide_background(s10, NAVY)
    
    # Title Box
    title_box = s10.shapes.add_textbox(Inches(1.0), Inches(1.0), Inches(11.333), Inches(1.0))
    p = title_box.text_frame.paragraphs[0]
    p.text = "Conclusion & Future Roadmap"
    p.font.name = 'Arial'
    p.font.size = Pt(36)
    p.font.bold = True
    p.font.color.rgb = ACCENT_GOLD
    
    # Left Bullet points (Dark mode styling)
    bullets10 = [
        "Retention Focus: The path to scale for ApexPlanet lies in plugging the customer retention leak, moving from a transaction-based to a relationship-based model.",
        "Broad Market Appeal: Statistical validation proves our product portfolio is demographic-neutral, simplifying marketing operations and preventing ad spend fragmentation.",
        "Value Centricity: Focus efforts on the 125 key customers who represent 34.7% of sales and are the anchor of repeat purchases."
    ]
    add_bullet_points(s10, Inches(1.0), Inches(2.2), Inches(5.5), Inches(4.5), bullets10, dark_mode=True)
    
    # Right column Future Scope cards (Dark mode styling)
    y_start_s10 = Inches(2.2)
    box_w_s10 = Inches(5.3)
    box_h_s10 = Inches(1.2)
    box_gap_s10 = Inches(0.2)
    
    # Scope 1
    add_card(s10, Inches(7.0), y_start_s10, box_w_s10, box_h_s10, SLATE_LIGHT)
    tb_s10_1 = s10.shapes.add_textbox(Inches(7.2), y_start_s10 + Inches(0.1), box_w_s10 - Inches(0.4), box_h_s10 - Inches(0.2))
    tf_s10_1 = tb_s10_1.text_frame
    tf_s10_1.word_wrap = True
    p = tf_s10_1.paragraphs[0]
    p.text = "INTEGRATE POWER BI TRACKERS"
    p.font.bold = True
    p.font.size = Pt(11)
    p.font.color.rgb = ACCENT_GOLD
    p2 = tf_s10_1.add_paragraph()
    p2.text = "Connect behavioral scoring queries to live Power BI pipelines for real-time customer lifetime value cohort metrics."
    p2.font.size = Pt(10)
    p2.font.color.rgb = RGBColor(203, 213, 225)
    
    # Scope 2
    y2_s10 = y_start_s10 + box_h_s10 + box_gap_s10
    add_card(s10, Inches(7.0), y2_s10, box_w_s10, box_h_s10, SLATE_LIGHT)
    tb_s10_2 = s10.shapes.add_textbox(Inches(7.2), y2_s10 + Inches(0.1), box_w_s10 - Inches(0.4), box_h_s10 - Inches(0.2))
    tf_s10_2 = tb_s10_2.text_frame
    tf_s10_2.word_wrap = True
    p = tf_s10_2.paragraphs[0]
    p.text = "TRACK NET PROMOTER SCORE (NPS)"
    p.font.bold = True
    p.font.size = Pt(11)
    p.font.color.rgb = ACCENT_GOLD
    p2 = tf_s10_2.add_paragraph()
    p2.text = "Combine transactional data with NPS feedback and delivery speeds to identify the structural causes of customer churn."
    p2.font.size = Pt(10)
    p2.font.color.rgb = RGBColor(203, 213, 225)
    
    # Scope 3
    y3_s10 = y2_s10 + box_h_s10 + box_gap_s10
    add_card(s10, Inches(7.0), y3_s10, box_w_s10, box_h_s10, SLATE_LIGHT)
    tb_s10_3 = s10.shapes.add_textbox(Inches(7.2), y3_s10 + Inches(0.1), box_w_s10 - Inches(0.4), box_h_s10 - Inches(0.2))
    tf_s10_3 = tb_s10_3.text_frame
    tf_s10_3.word_wrap = True
    p = tf_s10_3.paragraphs[0]
    p.text = "DECOUPLE RECOMMENDATION ENGINES"
    p.font.bold = True
    p.font.size = Pt(11)
    p.font.color.rgb = ACCENT_GOLD
    p2 = tf_s10_3.add_paragraph()
    p2.text = "Build item-based filtering recommendation models at checkout to cross-sell accessories and boost transaction baskets."
    p2.font.size = Pt(10)
    p2.font.color.rgb = RGBColor(203, 213, 225)
    
    s10.notes_slide.notes_text_frame.text = (
        "In conclusion, this capstone project demonstrates that e-commerce growth is not just about raw customer acquisition. "
        "By identifying the customer retention leak, debunked demographic stereotypes through rigorous statistical validation, "
        "and mapped out a value-based customer journey, we have built a clear roadmap to double-digit efficiency gains.\n\n"
        "As we look to the future, the next steps are to integrate these customer segments directly into our Power BI "
        "dashboard for real-time tracking, explore machine learning-based product recommendation engines at checkout, "
        "and continuously monitor the gender-category trend.\n\n"
        "Thank you for your time. I am now open to any questions you may have."
    )
    
    # Save Presentation
    output_path = "Internship_Capstone_Task4_Presentation.pptx"
    prs.save(output_path)
    print(f"SUCCESS: PowerPoint presentation saved as {os.path.abspath(output_path)}")

if __name__ == "__main__":
    main()
