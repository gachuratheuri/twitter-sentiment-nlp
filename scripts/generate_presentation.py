from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "presentation.pptx"
IMG = ROOT / "images"

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

NAVY = RGBColor(22, 38, 59)
TEAL = RGBColor(45, 139, 150)
CORAL = RGBColor(220, 105, 116)
GREEN = RGBColor(109, 170, 69)
LIGHT = RGBColor(246, 248, 250)
DARK = RGBColor(35, 39, 47)
MUTED = RGBColor(95, 105, 118)
WHITE = RGBColor(255, 255, 255)


def set_bg(slide, color=WHITE):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_title(slide, title, subtitle=None):
    box = slide.shapes.add_textbox(Inches(0.65), Inches(0.35), Inches(12), Inches(0.8))
    p = box.text_frame.paragraphs[0]
    p.text = title
    p.font.size = Pt(30)
    p.font.bold = True
    p.font.color.rgb = NAVY
    if subtitle:
        sub = slide.shapes.add_textbox(Inches(0.68), Inches(1.05), Inches(11.6), Inches(0.4))
        sp = sub.text_frame.paragraphs[0]
        sp.text = subtitle
        sp.font.size = Pt(14)
        sp.font.color.rgb = MUTED


def add_footer(slide, n):
    line = slide.shapes.add_shape(1, Inches(0.65), Inches(7.05), Inches(12), Inches(0.01))
    line.fill.solid()
    line.fill.fore_color.rgb = RGBColor(225, 230, 235)
    line.line.color.rgb = RGBColor(225, 230, 235)
    box = slide.shapes.add_textbox(Inches(10.7), Inches(7.08), Inches(1.9), Inches(0.25))
    p = box.text_frame.paragraphs[0]
    p.text = f"Twitter Sentiment NLP | {n}"
    p.font.size = Pt(8)
    p.font.color.rgb = MUTED
    p.alignment = PP_ALIGN.RIGHT


def add_bullets(slide, items, x, y, w, h, size=18):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.clear()
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = item
        p.level = 0
        p.font.size = Pt(size)
        p.font.color.rgb = DARK
        p.space_after = Pt(10)


def add_metric_card(slide, x, y, w, h, value, label, color):
    shape = slide.shapes.add_shape(5, Inches(x), Inches(y), Inches(w), Inches(h))
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.color.rgb = color
    tf = shape.text_frame
    tf.clear()
    p = tf.paragraphs[0]
    p.text = value
    p.font.size = Pt(30)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER
    p2 = tf.add_paragraph()
    p2.text = label
    p2.font.size = Pt(12)
    p2.font.color.rgb = WHITE
    p2.alignment = PP_ALIGN.CENTER


def add_section_label(slide, text, x, y, color=TEAL):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(4.5), Inches(0.35))
    p = box.text_frame.paragraphs[0]
    p.text = text.upper()
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = color


slide = prs.slides.add_slide(prs.slide_layouts[6])
set_bg(slide, LIGHT)
bar = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(13.333), Inches(0.18))
bar.fill.solid()
bar.fill.fore_color.rgb = TEAL
bar.line.color.rgb = TEAL
box = slide.shapes.add_textbox(Inches(0.8), Inches(1.35), Inches(8.9), Inches(1.6))
p = box.text_frame.paragraphs[0]
p.text = "Twitter Sentiment Analysis"
p.font.size = Pt(42)
p.font.bold = True
p.font.color.rgb = NAVY
p2 = box.text_frame.add_paragraph()
p2.text = "Apple & Google Product Feedback"
p2.font.size = Pt(26)
p2.font.color.rgb = TEAL
add_bullets(slide, ["Phase 4 NLP Project", "Stakeholder audience: product marketing and customer experience teams", "Goal: turn high-volume tweets into actionable sentiment signals"], 0.85, 3.45, 8.4, 1.5, 17)
add_metric_card(slide, 10.0, 1.55, 2.35, 1.05, "0.7448", "Final weighted F1", TEAL)
add_metric_card(slide, 10.0, 2.9, 2.35, 1.05, "3,886", "Tweets analyzed", NAVY)
add_metric_card(slide, 10.0, 4.25, 2.35, 1.05, "3", "Sentiment classes", CORAL)
add_footer(slide, 1)

slide = prs.slides.add_slide(prs.slide_layouts[6])
set_bg(slide)
add_title(slide, "The Business Problem", "Product teams need faster visibility into customer sentiment at social media scale.")
add_section_label(slide, "Challenge", 0.8, 1.65, CORAL)
add_bullets(slide, ["Apple and Google product launches generate more tweets than teams can review manually.", "Negative feedback can spread quickly after product issues, bugs, or disappointing releases.", "Positive feedback is also valuable because it reveals language that can strengthen marketing campaigns."], 0.8, 2.05, 5.8, 2.7, 19)
add_section_label(slide, "Business Value", 7.05, 1.65, TEAL)
add_bullets(slide, ["Automatically classify tweets as positive, negative, or neutral.", "Prioritize likely negative tweets for analyst review.", "Track sentiment trends over time and identify common praise or complaint themes."], 7.05, 2.05, 5.3, 2.7, 19)
add_metric_card(slide, 4.85, 5.55, 3.6, 0.85, "Triage, not replacement", "The model supports human decision-making", NAVY)
add_footer(slide, 2)

slide = prs.slides.add_slide(prs.slide_layouts[6])
set_bg(slide, LIGHT)
add_title(slide, "Data Used for the Project", "Human-labeled tweets about Apple and Google products from CrowdFlower / data.world.")
add_metric_card(slide, 0.85, 1.65, 2.65, 1.05, "3,886", "Local rows", NAVY)
add_metric_card(slide, 3.8, 1.65, 2.65, 1.05, "57.8%", "Neutral after mapping", GREEN)
add_metric_card(slide, 6.75, 1.65, 2.65, 1.05, "31.4%", "Negative", CORAL)
add_metric_card(slide, 9.7, 1.65, 2.65, 1.05, "10.9%", "Positive", TEAL)
add_bullets(slide, ["Input feature: raw tweet text", "Context field: product or brand receiving the emotion", "Target label: human-assigned sentiment", "Limitation: short, older tweets with limited context and possible sarcasm"], 1.0, 3.25, 11.4, 2.4, 20)
add_footer(slide, 3)

slide = prs.slides.add_slide(prs.slide_layouts[6])
set_bg(slide)
add_title(slide, "How the Model Works", "A simple, interpretable NLP pipeline converts text into sentiment predictions.")
steps = [
    ("1", "Clean text", "Remove URLs, mentions, punctuation; preserve hashtag words"),
    ("2", "Normalize language", "Lowercase, tokenize, remove stopwords, lemmatize with NLTK"),
    ("3", "Vectorize", "Convert tweets into TF-IDF unigram and bigram features"),
    ("4", "Classify", "Train models to predict positive, negative, or neutral sentiment"),
]
for i, (num, title, desc) in enumerate(steps):
    x = 0.8 + i * 3.15
    add_metric_card(slide, x, 1.75, 0.65, 0.65, num, "", TEAL if i < 3 else CORAL)
    t = slide.shapes.add_textbox(Inches(x), Inches(2.55), Inches(2.65), Inches(0.45))
    p = t.text_frame.paragraphs[0]
    p.text = title
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = NAVY
    d = slide.shapes.add_textbox(Inches(x), Inches(3.05), Inches(2.65), Inches(1.3))
    p = d.text_frame.paragraphs[0]
    p.text = desc
    p.font.size = Pt(13)
    p.font.color.rgb = DARK
add_bullets(slide, ["TF-IDF and model fitting happen inside scikit-learn pipelines, which prevents test-set leakage.", "NLTK satisfies the Phase 4 requirement for using a non-scikit-learn NLP package."], 1.1, 5.35, 11.0, 1.0, 17)
add_footer(slide, 4)

slide = prs.slides.add_slide(prs.slide_layouts[6])
set_bg(slide, LIGHT)
add_title(slide, "Iterative Modeling Results", "Each model improves on the prior approach using the same weighted F1 metric.")
models = [("Naïve Bayes", "0.7040", "Fast baseline"), ("Balanced Logistic Regression", "0.7349", "Improves class imbalance handling"), ("Tuned Logistic Regression", "0.7448", "Final model selected")]
for i, (name, score, note) in enumerate(models):
    x = 1.0 + i * 4.1
    color = NAVY if i == 0 else TEAL if i == 1 else CORAL
    add_metric_card(slide, x, 1.85, 3.15, 1.25, score, name, color)
    add_bullets(slide, [note], x + 0.1, 3.35, 2.95, 0.8, 15)
add_bullets(slide, ["Weighted F1 was chosen because the sentiment classes are imbalanced.", "The final model was evaluated once on held-out test data after tuning on training folds only."], 1.15, 5.2, 10.8, 1.1, 18)
add_footer(slide, 5)

slide = prs.slides.add_slide(prs.slide_layouts[6])
set_bg(slide)
add_title(slide, "Final Model Evaluation", "The confusion matrix shows where the model succeeds and where human review remains important.")
cm_path = IMG / "cm_tuned_logistic_regression_(final).png"
if cm_path.exists():
    slide.shapes.add_picture(str(cm_path), Inches(0.85), Inches(1.45), width=Inches(5.4))
add_bullets(slide, ["Final model: tuned Logistic Regression", "Held-out test weighted F1: 0.7448", "Best use case: triage and monitoring support", "Misclassifications still occur, so high-risk decisions should stay with human analysts"], 6.65, 1.8, 5.55, 3.2, 19)
add_footer(slide, 6)

slide = prs.slides.add_slide(prs.slide_layouts[6])
set_bg(slide, LIGHT)
add_title(slide, "What the Model Learned", "Coefficient analysis reveals words most associated with each sentiment class.")
top_words = IMG / "top_words_per_class.png"
if top_words.exists():
    slide.shapes.add_picture(str(top_words), Inches(0.75), Inches(1.35), width=Inches(11.9))
add_bullets(slide, ["Interpretable word patterns help stakeholders understand why predictions are made."], 1.25, 6.35, 10.6, 0.45, 15)
add_footer(slide, 7)

slide = prs.slides.add_slide(prs.slide_layouts[6])
set_bg(slide)
add_title(slide, "Recommendations and Next Steps", "Use the model as a practical proof of concept for social listening workflows.")
add_section_label(slide, "Recommended Use", 0.9, 1.55, TEAL)
add_bullets(slide, ["Deploy as an analyst triage layer for incoming tweets.", "Monitor sentiment trends by product release or campaign period.", "Review predicted negative tweets first when customer experience risk is high."], 0.9, 1.95, 5.5, 2.6, 18)
add_section_label(slide, "Before Production", 7.0, 1.55, CORAL)
add_bullets(slide, ["Retrain with newer tweets to reduce language drift.", "Add model monitoring to track changing vocabulary and performance.", "Explore transformer models if context, sarcasm, and phrasing become critical."], 7.0, 1.95, 5.35, 2.6, 18)
add_metric_card(slide, 4.25, 5.45, 4.85, 0.95, "Final takeaway", "Automated sentiment helps teams focus attention faster", NAVY)
add_footer(slide, 8)

prs.save(OUT)
print(f"Saved {OUT}")
