# 🛍️ E-commerce AI Assistant: Price Optimization & Customer Analytics

Complete AI system helping small e-commerce stores make smarter, data-driven decisions

## 🎯 Business Value

### Problems I Solve for E-commerce Stores:
- ❓ "How to set the right product price? " → Predictive pricing model based on market & reviews
- ⏱️ "Losing time in manual research?"     → Automated competitor data scraping  
- 📊 "Unclear customer behavior? "         → Smart customer segmentation using clustering
- 💬 "Data without insights? "             → Interactive dashboard for decision making

## 🎯 For E-commerce Business Owners

### How This Helps Your Store:

# Before - Manual Process
-  Guess product prices                 ❌
-  Manual competitor research           ❌  
-  No clear segmentation of customers   ❌

# After - AI-Powered System  
-  Predicts best price instantly        ✅
-  Automated market monitoring          ✅
-  Groups customers intelligently       ✅
        

## 🛠️ Technical Solution

### End-to-End Machine Learning Pipeline:

Data Scraping → Cleaning → EDA → ML Modeling → MLflow Tracking → Streamlit Dashboard → FastAPI → Docker → MLOps

🧩 1. Data Collection & Cleaning

- Automated scraping from e-commerce sites

- Extracted fields: product name, price, discount, rating, review count, brand

- Handled missing data, anomalies, and standardization

📊 2. Exploratory Data Analysis (EDA)

- Visualized price distributions, discounts, and correlations

- Discovered key price drivers: brand reputation, discount level, and reviews

🤖 3. Machine Learning Models

- ML Models: Gradient Boosting, Random Forest, Decision Trees

- Accuracy: 82.8% (R2 Score) - Outperforms manual pricing

📈 4. MLflow Tracking

- All experiments tracked (metrics, parameters, artifacts)

- Best model registered for deployment

🎨 5. Streamlit Dashboard

- Displays pricing insights and competitor trends

- Shows customer clusters & product categories

- Built for non-technical e-commerce owners

🔌 6. FastAPI Backend

- RESTful API serving predictions (price suggestions, customer segments)

🐳 7. Docker Deployment

- Containerized dashboard + API for easy deployment

⚙️ 8. MLOps (Work in Progress)

- ✅ MLflow for tracking and model registry

- 🚀 GitHub Actions (CI/CD automation in progress)

- 📈 Plan to add data drift monitoring + auto retraining pipeline


## ⚙️ Project Structure

- 📁 E-commerce AI Assistant/
- ├── 📂 data/               # Raw & processed data
- ├── 📂 notebooks/          # Cleaning & EDA & experiments
- ├── 📂 models/             # Trained models
- ├── 📂 dashboard/          # Streamlit app
- ├── 📂 api/                # FastAPI endpoints
- ├── 📂 mlruns/             # Experiment MLflow tracking
- ├── 📂 docker/             # Docker setup
- └── 📂 .github/workflows/  # CI/CD automation

## 🚀 Quick Start
### Run Locally:

# 1. Clone repository
git clone https://github.com/abderrahimsikou/E-commerce-AI-Assistant-Price-Optimization-Customer-Analytics.git

# 2. Build and run with Docker
- docker build -t ecommerce-ml .
- docker run -p 8502:8501 -p 8001:8000 ecommerce-ml

# 3. Access the system
- Dashboard: http://localhost:8502
- API Docs: http://localhost:8001/docs
- MLflow: http://localhost:5000








