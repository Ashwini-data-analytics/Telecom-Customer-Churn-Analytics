
from pathlib import Path

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE


# ============================================================
# 1. PROJECT PATH
# ============================================================

SCRIPT_DIR = Path(__file__).resolve().parent

PROJECT_ROOT = None

for folder in [SCRIPT_DIR, *SCRIPT_DIR.parents]:
    if (folder / "Dataset").exists() and (folder / "reports").exists():
        PROJECT_ROOT = folder
        break

if PROJECT_ROOT is None:
    raise FileNotFoundError(
        "Project root not found. Save this script inside your "
        "Telecom project folder or its subfolder."
    )

OUTPUT_DIR = PROJECT_ROOT / "reports" / "presentation"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = (
    OUTPUT_DIR / "Telecom_Customer_Churn_Analytics_Presentation.pptx"
)


# ============================================================
# 2. PRESENTATION SETTINGS
# ============================================================

prs = Presentation()

prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

BLANK = prs.slide_layouts[6]

NAVY = RGBColor(19, 35, 60)
DARK = RGBColor(29, 47, 73)
BLUE = RGBColor(44, 112, 190)
TEAL = RGBColor(20, 151, 151)
LIGHT = RGBColor(239, 244, 249)
WHITE = RGBColor(255, 255, 255)
GREY = RGBColor(100, 116, 139)
PALE_BLUE = RGBColor(220, 235, 249)
PALE_TEAL = RGBColor(218, 242, 239)
PALE_ORANGE = RGBColor(250, 237, 218)
ORANGE = RGBColor(211, 132, 46)
RED = RGBColor(190, 75, 75)


# ============================================================
# 3. REUSABLE DESIGN FUNCTIONS
# ============================================================

def add_background(slide, color=LIGHT):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        0, 0,
        prs.slide_width,
        prs.slide_height
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()

    slide.shapes._spTree.remove(shape._element)
    slide.shapes._spTree.insert(2, shape._element)


def add_text(
    slide,
    text,
    x,
    y,
    w,
    h,
    size=18,
    color=DARK,
    bold=False,
    align=PP_ALIGN.LEFT
):
    box = slide.shapes.add_textbox(
        Inches(x), Inches(y), Inches(w), Inches(h)
    )

    tf = box.text_frame
    tf.clear()
    tf.word_wrap = True
    tf.margin_left = Inches(0.08)
    tf.margin_right = Inches(0.08)
    tf.margin_top = Inches(0.04)
    tf.margin_bottom = Inches(0.04)

    for index, line in enumerate(text.split("\n")):
        p = tf.paragraphs[0] if index == 0 else tf.add_paragraph()
        p.text = line
        p.alignment = align
        p.space_after = Pt(7)

        for run in p.runs:
            run.font.name = "Aptos"
            run.font.size = Pt(size)
            run.font.bold = bold
            run.font.color.rgb = color

    return box


def add_title(slide, title, subtitle=None):
    add_text(
        slide, title,
        0.55, 0.35, 12.2, 0.55,
        27, NAVY, True
    )

    slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(0.58), Inches(1.02),
        Inches(1.05), Inches(0.055)
    ).fill.solid()

    if subtitle:
        add_text(
            slide, subtitle,
            0.6, 1.12, 12, 0.42,
            12, GREY
        )


def add_footer(slide, slide_number):
    add_text(
        slide,
        "TELECOM CUSTOMER CHURN ANALYTICS",
        0.55, 7.12, 9, 0.2,
        8, GREY, True
    )

    add_text(
        slide,
        f"{slide_number:02d} / 14",
        11.9, 7.1, 0.8, 0.2,
        9, GREY, True,
        PP_ALIGN.RIGHT
    )


def new_slide(title, subtitle=None):
    slide = prs.slides.add_slide(BLANK)
    add_background(slide)
    add_title(slide, title, subtitle)
    return slide


def add_card(
    slide,
    x, y, w, h,
    heading,
    body,
    accent=BLUE,
    body_size=14
):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(x), Inches(y),
        Inches(w), Inches(h)
    )

    shape.fill.solid()
    shape.fill.fore_color.rgb = WHITE
    shape.line.color.rgb = RGBColor(220, 228, 237)

    bar = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(x), Inches(y),
        Inches(0.07), Inches(h)
    )
    bar.fill.solid()
    bar.fill.fore_color.rgb = accent
    bar.line.fill.background()

    add_text(
        slide, heading,
        x + 0.2, y + 0.15, w - 0.35, 0.38,
        15, NAVY, True
    )

    add_text(
        slide, body,
        x + 0.2, y + 0.62, w - 0.4, h - 0.72,
        body_size, DARK
    )


def add_bullets(slide, items, x, y, w, h, size=17):
    content = "\n".join("•  " + item for item in items)

    add_text(
        slide, content,
        x, y, w, h,
        size, DARK
    )


def add_metric(slide, x, y, w, value, label, accent=BLUE):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(x), Inches(y),
        Inches(w), Inches(1.25)
    )

    shape.fill.solid()
    shape.fill.fore_color.rgb = WHITE
    shape.line.color.rgb = RGBColor(220, 228, 237)

    add_text(
        slide, value,
        x + 0.12, y + 0.12, w - 0.24, 0.5,
        25, accent, True,
        PP_ALIGN.CENTER
    )

    add_text(
        slide, label,
        x + 0.12, y + 0.7, w - 0.24, 0.35,
        11, GREY, True,
        PP_ALIGN.CENTER
    )


def add_bar_chart(slide, title, items, x, y, w, h, max_value):
    add_text(
        slide, title,
        x, y, w, 0.38,
        16, NAVY, True
    )

    label_width = 2.35
    bar_width = w - label_width - 0.85
    row_height = (h - 0.5) / len(items)

    for index, (label, value) in enumerate(items):
        current_y = y + 0.55 + index * row_height

        add_text(
            slide, label,
            x, current_y, label_width, 0.28,
            10, DARK
        )

        background = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE,
            Inches(x + label_width), Inches(current_y + 0.025),
            Inches(bar_width), Inches(0.2)
        )
        background.fill.solid()
        background.fill.fore_color.rgb = RGBColor(222, 230, 239)
        background.line.fill.background()

        actual_width = max(0.03, bar_width * value / max_value)

        bar = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE,
            Inches(x + label_width), Inches(current_y + 0.025),
            Inches(actual_width), Inches(0.2)
        )
        bar.fill.solid()
        bar.fill.fore_color.rgb = BLUE
        bar.line.fill.background()

        add_text(
            slide, f"{value:.2f}%",
            x + label_width + bar_width + 0.08,
            current_y - 0.02,
            0.7, 0.28,
            10, NAVY, True
        )


# ============================================================
# 4. SLIDE 1 - TITLE
# ============================================================

slide = prs.slides.add_slide(BLANK)
add_background(slide, NAVY)

add_text(
    slide,
    "TELECOM CUSTOMER\nCHURN ANALYTICS",
    0.9, 1.55, 11.5, 1.65,
    36, WHITE, True,
    PP_ALIGN.CENTER
)

add_text(
    slide,
    "Customer Behaviour | Data Analysis | Business Insights",
    1.1, 3.45, 11.1, 0.55,
    19, PALE_BLUE,
    False,
    PP_ALIGN.CENTER
)

slide.shapes.add_shape(
    MSO_SHAPE.RECTANGLE,
    Inches(5.6), Inches(4.25),
    Inches(2.1), Inches(0.07)
).fill.solid()

add_text(
    slide,
    "A Data Analytics Portfolio Project",
    2, 4.7, 9.3, 0.5,
    17, WHITE, False,
    PP_ALIGN.CENTER
)

add_text(
    slide,
    "Prepared by: Ashwini Mali",
    2, 5.8, 9.3, 0.4,
    14, PALE_BLUE, False,
    PP_ALIGN.CENTER
)

add_footer(slide, 1)


# ============================================================
# 5. SLIDE 2 - BUSINESS PROBLEM
# ============================================================

slide = new_slide(
    "Business Problem & Project Objectives",
    "Understanding customer churn and identifying business improvement opportunities"
)

add_card(
    slide, 0.65, 1.85, 5.85, 2.0,
    "Business Problem",
    "Customer churn affects customer retention and recurring business revenue. "
    "The business needs to understand which customer segments show higher churn "
    "and where retention efforts should receive attention.",
    BLUE
)

add_card(
    slide, 6.8, 1.85, 5.85, 2.0,
    "Project Objective",
    "Analyze customer data to identify churn patterns across contract types, "
    "tenure, internet services, payment methods and customer characteristics.",
    TEAL
)

add_card(
    slide, 0.65, 4.15, 3.8, 1.65,
    "Analyze",
    "Understand churn distribution and customer behaviour.",
    BLUE
)

add_card(
    slide, 4.75, 4.15, 3.8, 1.65,
    "Identify",
    "Find customer segments with higher churn rates.",
    TEAL
)

add_card(
    slide, 8.85, 4.15, 3.8, 1.65,
    "Recommend",
    "Translate findings into practical business actions.",
    ORANGE
)

add_footer(slide, 2)


# ============================================================
# 6. SLIDE 3 - DATASET OVERVIEW
# ============================================================

slide = new_slide(
    "Dataset Overview",
    "IBM Telco Customer Churn dataset"
)

add_metric(slide, 0.8, 1.85, 2.7, "7,043", "CUSTOMER RECORDS")
add_metric(slide, 3.75, 1.85, 2.7, "21", "DATASET COLUMNS")
add_metric(slide, 6.7, 1.85, 2.7, "1,869", "CHURNED CUSTOMERS", RED)
add_metric(slide, 9.65, 1.85, 2.7, "5,174", "RETAINED CUSTOMERS", TEAL)

add_card(
    slide, 0.8, 3.55, 5.7, 2.0,
    "Customer Information",
    "Customer ID, gender, senior citizen status, partner and dependents.",
    BLUE
)

add_card(
    slide, 6.8, 3.55, 5.7, 2.0,
    "Services & Billing",
    "Tenure, internet service, additional services, contract, payment method, "
    "monthly charges, total charges and churn status.",
    TEAL
)

add_text(
    slide,
    "Source file: WA_Fn-UseC_-Telco-Customer-Churn.csv",
    0.9, 6.05, 11.5, 0.35,
    12, GREY, True
)

add_footer(slide, 3)


# ============================================================
# 7. SLIDE 4 - DATA QUALITY
# ============================================================

slide = new_slide(
    "Data Cleaning & Quality Validation",
    "Data preparation performed before exploratory analysis"
)

add_metric(slide, 0.9, 1.85, 2.8, "0", "MISSING VALUES AFTER CLEANING")
add_metric(slide, 4.0, 1.85, 2.8, "0", "DUPLICATE ROWS")
add_metric(slide, 7.1, 1.85, 2.8, "0", "DUPLICATE CUSTOMER IDs")
add_metric(slide, 10.2, 1.85, 2.3, "7,043", "FINAL ROWS")

add_card(
    slide, 0.9, 3.55, 5.5, 1.9,
    "TotalCharges Handling",
    "11 blank TotalCharges records were identified. All belonged to customers "
    "with tenure equal to zero. These values were converted to 0.",
    BLUE
)

add_card(
    slide, 6.8, 3.55, 5.5, 1.9,
    "Validation",
    "Data types, missing values, duplicate records and customer identifiers "
    "were checked. All 7,043 customer records were retained.",
    TEAL
)

add_text(
    slide,
    "Supporting outputs: missing values audit.csv | original vs cleaned comparison.csv",
    0.9, 5.95, 11.5, 0.4,
    11, GREY
)

add_footer(slide, 4)


# ============================================================
# 8. SLIDE 5 - TECHNOLOGIES
# ============================================================

slide = new_slide(
    "Technologies & Tools Used",
    "Tools actually used in this project workflow"
)

add_card(
    slide, 0.75, 1.75, 3.8, 1.55,
    "Python",
    "Pandas, NumPy, Matplotlib and Seaborn for data preparation, analysis and visualization.",
    BLUE
)

add_card(
    slide, 4.75, 1.75, 3.8, 1.55,
    "PostgreSQL",
    "SQL-based data validation and business analysis.",
    TEAL
)

add_card(
    slide, 8.75, 1.75, 3.8, 1.55,
    "Microsoft Excel",
    "Data analysis and Excel dashboard.",
    ORANGE
)

add_card(
    slide, 0.75, 3.7, 3.8, 1.55,
    "Power BI",
    "Data modeling, Power Query, DAX measures, interactive report pages and navigation.",
    TEAL
)

add_card(
    slide, 4.75, 3.7, 3.8, 1.55,
    "Development Environment",
    "PyCharm and Jupyter Notebook.",
    BLUE
)

add_card(
    slide, 8.75, 3.7, 3.8, 1.55,
    "Project Deliverables",
    "15 EDA charts, 13 business-insight CSV outputs, audit reports and documentation.",
    ORANGE
)

add_footer(slide, 5)


# ============================================================
# 9. SLIDE 6 - OVERALL CHURN
# ============================================================

slide = new_slide(
    "Overall Customer Churn Performance",
    "Customer retention and churn distribution"
)

add_metric(slide, 1.0, 1.9, 3.1, "26.54%", "OVERALL CHURN RATE", RED)
add_metric(slide, 5.1, 1.9, 3.1, "73.46%", "RETENTION RATE", TEAL)
add_metric(slide, 9.2, 1.9, 3.1, "1,869", "CHURNED CUSTOMERS", RED)

add_bar_chart(
    slide,
    "Customer Distribution",
    [
        ("Churned", 26.54),
        ("Retained", 73.46)
    ],
    1.5, 4.0, 9.8, 1.7,
    100
)

add_text(
    slide,
    "Business observation: More than one-quarter of customers in the dataset have churned.",
    1.1, 6.1, 11, 0.4,
    14, NAVY, True
)

add_footer(slide, 6)


# ============================================================
# 10. SLIDE 7 - CONTRACT AND TENURE
# ============================================================

slide = new_slide(
    "Contract & Tenure Analysis",
    "Churn rates across contract types and customer tenure groups"
)

add_bar_chart(
    slide,
    "Churn by Contract Type",
    [
        ("Month-to-month", 42.71),
        ("One year", 11.27),
        ("Two year", 2.83)
    ],
    0.8, 1.8, 5.8, 3.4,
    50
)

add_bar_chart(
    slide,
    "Churn by Tenure Group",
    [
        ("0–12 months", 47.44),
        ("13–24 months", 28.71),
        ("25–48 months", 20.39),
        ("49–72 months", 9.51)
    ],
    6.8, 1.8, 5.8, 3.4,
    50
)

add_card(
    slide, 1.0, 5.45, 11.2, 1.10,
    "Key Insight",
    "Month-to-month contracts and customers in their first year show substantially higher churn rates.",
    ORANGE,
    12
)

add_footer(slide, 7)


# ============================================================
# 11. SLIDE 8 - INTERNET AND PAYMENT
# ============================================================

slide = new_slide(
    "Internet Service & Payment Analysis",
    "Comparing churn across service and payment categories"
)

add_bar_chart(
    slide,
    "Churn by Internet Service",
    [
        ("Fiber optic", 41.89),
        ("DSL", 18.96),
        ("No internet", 7.40)
    ],
    0.8, 1.8, 5.8, 3.2,
    50
)

add_bar_chart(
    slide,
    "Churn by Payment Method",
    [
        ("Electronic check", 45.29),
        ("Mailed check", 19.11),
        ("Bank transfer (auto.)", 16.71),
        ("Credit card (auto.)", 15.24)
    ],
    6.8, 1.8, 5.8, 3.2,
    50
)

add_card(
    slide, 1.0, 5.45, 11.2, 0.95,
    "Key Insight",
    "Fiber optic customers and electronic check users show higher churn rates in their respective categories.",
    TEAL,
    12
)

add_footer(slide, 8)


# ============================================================
# 12. SLIDE 9 - CUSTOMER BEHAVIOUR
# ============================================================

slide = new_slide(
    "Customer Behaviour & Churn Insights",
    "Comparing churned and retained customer characteristics"
)

add_text(
    slide,
    "AVERAGE CUSTOMER METRICS",
    0.85, 1.65, 5, 0.35,
    15, NAVY, True
)

add_card(
    slide, 0.8, 2.1, 3.8, 1.35,
    "Average Tenure",
    "Churned: 17.98 months\nRetained: 37.57 months",
    BLUE
)

add_card(
    slide, 4.75, 2.1, 3.8, 1.35,
    "Average Monthly Charges",
    "Churned: 74.44\nRetained: 61.27",
    TEAL
)

add_card(
    slide, 8.7, 2.1, 3.8, 1.35,
    "Average Total Charges",
    "Churned: 1,531.80\nRetained: 2,549.91",
    ORANGE
)

add_text(
    slide,
    "ADDITIONAL CUSTOMER SEGMENT INSIGHTS",
    0.85, 4.0, 8, 0.35,
    15, NAVY, True
)

add_bullets(
    slide,
    [
        "Senior citizen customers: 41.68% churn.",
        "Customers without Tech Support: 41.64% churn.",
        "Customers without partner/dependents: 34.24% churn.",
        "Paperless billing customers: 33.57% churn."
    ],
    1.0, 4.5, 11, 1.7,
    16
)

add_footer(slide, 9)


# ============================================================
# 13. SLIDE 10 - BUSINESS DECISIONS
# ============================================================

slide = new_slide(
    "Key Business Decisions",
    "What should the business prioritize based on the analysis?"
)

add_card(
    slide, 0.75, 1.75, 5.75, 1.65,
    "01 | Contract Retention",
    "Prioritize month-to-month customers because this segment has a 42.71% churn rate. Evaluate suitable longer-term contract incentives.",
    BLUE
)

add_card(
    slide, 6.8, 1.75, 5.75, 1.65,
    "02 | Early-Tenure Retention",
    "Prioritize customers in their first 12 months, where the observed churn rate is 47.44%.",
    RED
)

add_card(
    slide, 0.75, 3.75, 5.75, 1.65,
    "03 | Fiber Service Investigation",
    "Investigate service quality, pricing, customer complaints and support experience for fiber optic customers.",
    TEAL
)

add_card(
    slide, 6.8, 3.75, 5.75, 1.65,
    "04 | Payment Experience",
    "Review the electronic-check payment journey and identify potential friction points before changing payment policies.",
    ORANGE
)

add_text(
    slide,
    "Decisions are based on observed churn patterns; further investigation is required before attributing causes.",
    0.9, 6.0, 11.6, 0.45,
    12, GREY, True
)

add_footer(slide, 10)


# ============================================================
# 14. SLIDE 11 - RECOMMENDATIONS
# ============================================================

slide = new_slide(
    "Business Recommendations",
    "Actionable recommendations derived from customer analytics"
)

recommendations = [
    (
        "High Priority | Early Retention",
        "Create a structured onboarding process and 30/60/90-day customer follow-ups."
    ),
    (
        "High Priority | Contract Strategy",
        "Test suitable incentives for annual and two-year contracts."
    ),
    (
        "High Priority | Fiber Experience",
        "Investigate service quality, pricing, complaints and support issues."
    ),
    (
        "Medium Priority | Payment Journey",
        "Review electronic-check friction and communicate available payment options."
    ),
    (
        "Medium Priority | Customer Support",
        "Review support needs among customers without Tech Support."
    ),
    (
        "Medium Priority | Monitoring",
        "Monitor churn rates across contract, tenure, service and payment segments."
    )
]

positions = [
    (0.75, 1.65), (6.8, 1.65),
    (0.75, 3.20), (6.8, 3.20),
    (0.75, 4.75), (6.8, 4.75)
]

for (heading, body), (x, y) in zip(recommendations, positions):
    add_card(
        slide, x, y, 5.75, 1.35,
        heading, body,
        BLUE if "High" in heading else TEAL,
        12
    )

add_footer(slide, 11)


# ============================================================
# 15. SLIDE 12 - IMPLEMENTATION ROADMAP
# ============================================================

slide = new_slide(
    "Implementation Roadmap",
    "Turning analytical findings into measurable business action"
)

roadmap = [
    (
        "01 | IDENTIFY",
        "Segment customers by contract, tenure, internet service and payment method."
    ),
    (
        "02 | INVESTIGATE",
        "Review complaints, pricing, service quality and payment experience."
    ),
    (
        "03 | PILOT",
        "Test targeted retention campaigns and customer-support improvements."
    ),
    (
        "04 | MEASURE",
        "Track churn rate, retention rate, campaign response and customer satisfaction."
    ),
    (
        "05 | OPTIMIZE",
        "Compare pilot results and expand only strategies showing measurable improvement."
    )
]

for i, (heading, body) in enumerate(roadmap):
    y = 1.65 + i * 0.94

    circle = slide.shapes.add_shape(
        MSO_SHAPE.OVAL,
        Inches(0.9), Inches(y + 0.05),
        Inches(0.55), Inches(0.55)
    )
    circle.fill.solid()
    circle.fill.fore_color.rgb = BLUE if i % 2 == 0 else TEAL
    circle.line.fill.background()

    add_text(
        slide, str(i + 1),
        0.9, y + 0.15, 0.55, 0.3,
        14, WHITE, True,
        PP_ALIGN.CENTER
    )

    add_text(
        slide, heading,
        1.75, y, 2.5, 0.35,
        14, NAVY, True
    )

    add_text(
        slide, body,
        4.1, y, 8.1, 0.55,
        13, DARK
    )

add_footer(slide, 12)


# ============================================================
# 16. SLIDE 13 - CONCLUSION
# ============================================================

slide = new_slide(
    "Project Conclusion",
    "What the analysis tells us about customer churn"
)

add_card(
    slide, 0.8, 1.7, 5.7, 1.4,
    "Overall Churn",
    "26.54% of customers in the dataset have churned, highlighting a customer-retention challenge.",
    RED
)

add_card(
    slide, 6.8, 1.7, 5.7, 1.4,
    "Contract & Tenure",
    "Month-to-month customers show 42.71% churn, while customers in their first year show 47.44%.",
    BLUE
)

add_card(
    slide, 0.8, 3.45, 5.7, 1.4,
    "Service & Payment",
    "Fiber optic customers and electronic check users show higher churn rates in their respective categories.",
    TEAL
)

add_card(
    slide, 6.8, 3.45, 5.7, 1.4,
    "Customer Behaviour",
    "Churned customers have lower average tenure and total charges, but higher average monthly charges than retained customers.",
    ORANGE
)

add_text(
    slide,
    "FINAL BUSINESS TAKEAWAY",
    1.0, 5.25, 11.3, 0.35,
    16, NAVY, True,
    PP_ALIGN.CENTER
)

add_text(
    slide,
    "Retention efforts should prioritize early-tenure and month-to-month customers, "
    "while investigating service and payment experience. Combining customer "
    "segmentation, targeted initiatives and continuous monitoring can support "
    "more informed retention decisions.",
    1.1, 5.7, 11.1, 0.85,
    15, DARK, False,
    PP_ALIGN.CENTER
)

add_footer(slide, 13)


# ============================================================
# 17. SLIDE 14 - LIMITATIONS AND FUTURE SCOPE
# ============================================================

slide = new_slide(
    "Limitations & Future Scope",
    "Understanding what the current dataset can and cannot tell us"
)

add_card(
    slide, 0.8, 1.8, 5.7, 3.4,
    "Project Limitations",
    "• Customer-level dataset snapshot.\n"
    "• No detailed call logs or customer complaint history.\n"
    "• No network outage or detailed service usage history.\n"
    "• Analysis identifies associations, not confirmed causes.\n"
    "• Actual future revenue loss was not calculated.",
    RED,
    14
)

add_card(
    slide, 6.8, 1.8, 5.7, 3.4,
    "Future Scope",
    "• Integrate customer complaint and service-interaction data.\n"
    "• Improve customer-level churn monitoring.\n"
    "• Extend customer lifetime value analysis.\n"
    "• Evaluate retention campaigns using measurable outcomes.\n"
    "• Track service and payment experience over time.",
    TEAL,
    14
)

add_text(
    slide,
    "The current project provides a descriptive and business-focused view of churn. "
    "Future improvements depend on access to additional business data.",
    1.0, 5.7, 11.3, 0.65,
    14, NAVY, True,
    PP_ALIGN.CENTER
)

add_footer(slide, 14)


# ============================================================
# 18. SAVE PRESENTATION
# ============================================================

prs.save(OUTPUT_FILE)

print("=" * 60)
print("PRESENTATION CREATED SUCCESSFULLY")
print("=" * 60)
print("Project folder :", PROJECT_ROOT)
print("Total slides   :", len(prs.slides))
print("Output folder  :", OUTPUT_DIR)
print("Saved file     :", OUTPUT_FILE)
print("File exists    :", OUTPUT_FILE.exists())
print("=" * 60)
