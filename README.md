# Twitter Sentiment Analysis — Apple & Google Products

## Overview

This project builds an NLP multiclass text classifier that labels tweets about Apple and Google products as `positive`, `negative`, or `neutral`. The goal is to help product marketing, customer experience, and brand monitoring teams turn high-volume social media feedback into structured signals they can review and act on.

## Business Problem and Stakeholder

Apple and Google product teams receive more public feedback than they can manually read in real time. A sentiment classifier can help these teams:

- Detect spikes in negative customer feedback after releases or incidents
- Track positive and negative sentiment trends over time
- Identify common language associated with praise or complaints
- Prioritize human review of tweets that may require action

The primary stakeholder is an Apple or Google product marketing / customer experience team. Secondary stakeholders include social media analysts, PR teams, and brand monitoring teams.

## Dataset

The project uses the CrowdFlower / data.world Brands and Product Emotions dataset. The local project file contains `3,886` tweets with:

- `tweet_text` — raw tweet text
- `emotion_target` — product or brand receiving the emotion
- `sentiment` — human-labeled sentiment category

Dataset sources:

- [data.world CrowdFlower dataset](https://data.world/crowdflower/brands-and-product-emotions)
- [Kaggle mirror](https://www.kaggle.com/datasets/slythe/apple-twitter-sentiment-crowdflower)

## Methods

- **Data preparation:** URL, mention, punctuation, and stopword removal; hashtag word preservation; lowercasing; NLTK tokenization; NLTK lemmatization
- **Feature engineering:** TF-IDF vectorization with unigrams and bigrams
- **Modeling:** Multinomial Naïve Bayes baseline, balanced Logistic Regression, and tuned Logistic Regression
- **Validation:** Stratified 80/20 train-test split and 5-fold cross-validation inside GridSearchCV
- **Evaluation metric:** Weighted F1-score, selected because the sentiment classes are imbalanced
- **Explainability:** Logistic Regression coefficient analysis to identify words most predictive of each class

## Results

The final tuned Logistic Regression model achieved a weighted F1-score of `0.7448` on the held-out test set.

| Model | Weighted F1 |
|---|---:|
| Naïve Bayes baseline | `0.7040` |
| Logistic Regression with balanced class weights | `0.7349` |
| Tuned Logistic Regression | `0.7448` |

The final model is best interpreted as a proof of concept for analyst-assisted social media monitoring, not as a fully autonomous production decision system.

## Repository Structure

```text
twitter-sentiment-nlp/
├── README.md
├── twitter_sentiment_analysis.ipynb
├── tweet_product_company.csv
├── images/
│   ├── cm_naive_bayes_(baseline).png
│   ├── cm_logistic_regression_(balanced).png
│   ├── cm_tuned_logistic_regression_(final).png
│   └── top_words_per_class.png
└── .gitignore
```

## Reproduction Instructions

1. Clone this repository.
2. Confirm `tweet_product_company.csv` is in the repository root.
3. Install dependencies:

```bash
pip install pandas numpy matplotlib seaborn nltk scikit-learn
```

4. Open `twitter_sentiment_analysis.ipynb`.
5. Run all cells from top to bottom.
6. Generated charts will be saved in the `images/` folder.

## Presentation

The non-technical presentation should focus on stakeholder value:

- The business problem: product teams cannot manually monitor large volumes of tweets
- The solution: automated sentiment classification
- The data: human-labeled tweets about Apple and Google products
- The result: final weighted F1-score of `0.7448`
- The recommendation: use the model as an analyst triage tool and retrain with newer tweets before deployment

Add the final exported presentation file to the repository root as `presentation.pdf` when ready.
