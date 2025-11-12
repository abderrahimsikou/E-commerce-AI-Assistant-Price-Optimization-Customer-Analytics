# Enhanced_dashboard.py
import streamlit as st
import requests
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta

# Page Configuration
st.set_page_config(
    page_title="AI Analytics Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 10px;
        border-left: 4px solid #1f77b4;
    }
    .sidebar .sidebar-content {
        background-color: #f8f9fa;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state for navigation
if 'page' not in st.session_state:
    st.session_state.page = 'Price Prediction'

# SIDEBAR - Navigation
with st.sidebar:
    st.markdown("# 📊 AI Analytics Dashboard")
    st.markdown("---")
    
    # Navigation Menu
    selected_page = st.radio(
        "**Navigation Menu**",
        ["🏠 Dashboard Overview", "💰 Price Prediction", 
         "🎯 Customer Clustering", "📊 Analytics & Reports", "⚙️ System Info"],
        index=1  # Start with Price Prediction
    )
    
    st.session_state.page = selected_page
    
    st.markdown("---")
    st.markdown("### 🔍 Quick Stats")
    st.metric("Models Active", "4", "Ready")
    st.metric("API Status", "Online", "Healthy")
    st.metric("Today's Predictions", "24", "+8")
    
    st.markdown("---")
    st.markdown("### 🕒 Last Updated")
    st.write(f"{datetime.now().strftime('%Y-%m-%d %H:%M')}")

# --------------------MAIN CONTENT AREA---------------------
if st.session_state.page == "🏠 Dashboard Overview":
    st.markdown('<div class="main-header">🏠 Dashboard Overview</div>', unsafe_allow_html=True)
    
    # Key Metrics Row
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric("Total Predictions", "1,247", "12%")
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric("Avg. Accuracy", "94.2%", "2.1%")
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col3:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric("Active Users", "48", "8%")
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col4:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric("System Uptime", "99.8%", "0.2%")
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Charts Row
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📈 Prediction Trends")
        # Sample data - replace with your actual data
        trend_data = pd.DataFrame({
            'Date': pd.date_range('2024-01-01', periods=30, freq='D'),
            'Predictions': range(20, 50)
        })
        fig = px.line(trend_data, x='Date', y='Predictions', 
                     title="Daily Predictions Trend")
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("🎯 Model Performance")
        performance_data = pd.DataFrame({
            'Model': ['Price Prediction', 'Demand Forecast', 'Clustering', 'Recommendation'],
            'Accuracy': [94.2, 88.7, 91.5, 85.3]
        })
        fig = px.bar(performance_data, x='Model', y='Accuracy',
                    title="Model Accuracy Comparison")
        st.plotly_chart(fig, use_container_width=True)
        
# ------------------Price Prediction------------------
elif st.session_state.page == "💰 Price Prediction":
    st.markdown('<div class="main-header">💰 Price Prediction</div>', unsafe_allow_html=True)
    
    # Two-column layout for input form
    col1, col2 = st.columns([2, 1])
    
    with col1:
        with st.form("price_prediction_form"):
            st.subheader("Product Information")
            
            # Product Details
            prod_col1, prod_col2 = st.columns(2)
            
            with prod_col1:
                original_price = st.number_input(
                    "Original Price ($)", 
                    min_value=0.0, 
                    value=1500.0, 
                    step=50.0,
                    help="The initial price before any discounts"
                )
                discount = st.slider(
                    "Discount Percentage", 
                    0, 90, 10,
                    help="Discount rate applied to the product"
                )
                review_count = st.select_slider(
                    "Product Rating",
                    options=[1, 2, 3, 4, 5],
                    value=4,
                    help="Customer rating from 1 to 5 stars"
                )
            
            with prod_col2:
                official_store = st.radio(
                    "Official Store",
                    ["Yes", "No"],
                    index=0,
                    help="Whether sold through official store"
                )
                category = st.selectbox(
                    "Product Category",
                    ['maison-cuisine', 'beaute-sante', 'mode-male','mode-female', 'mode-kids', 'video-games', 'TV-high tech', 'Telephone', 'electromenager', 'informatique', 'sport', 'books']
                )
                top_brands = st.selectbox(
                    "Brand",
                    ['adidas', 'trendyol', 'moulinex', 'taurus', 'pulse', 'paris', 'maybelline', 'kenz', 'red', 'defacto','koton', 'sony', 'support', 'lenovo', 'nintendo', 'adaptateur', 'casque', 'samsung', 'smart', 'full', 'redmi', 'hp', 'book', 'other']
                )
            
            # Prediction button
            predict_btn = st.form_submit_button(
                "🎯 Predict Final Price",
                use_container_width=True
            )
    
    with col2:
        st.subheader("Quick Guide")
        st.info("""
        **How to use:**
        1. Fill product details
        2. Click predict button
        3. View results below
        
        **Sample Values:**
        - Phone: $1500, 10% off
        - Electronics: $800, 20% off
        - Fashion: $100, 30% off
        """)
    
    # Handle prediction
    if predict_btn:
        # Convert form data to API format
        api_data = {
            "original_price": original_price,
            "discount": discount,
            "review_count": review_count,
            "official_store": "1" if official_store == "Yes" else "0",
            "category": category,
            "top_brands": top_brands
        }
        
        # Show loading and call API
        with st.spinner("🔄 Analyzing product data and predicting price..."):
            try:
                response = requests.post("http://localhost:8000/predict", json=api_data)
                
                if response.status_code == 200:
                    result = response.json()
                    
                    if result["status"] == "success":
                        st.success("✅ Price prediction completed successfully!")
                        
                        # Display results in a nice layout
                        st.subheader("Prediction Results")
                        
                        res_col1, res_col2, res_col3 = st.columns(3)
                        
                        with res_col1:
                            st.metric(
                                label="Original Price",
                                value=f"${result['original_price']:,.2f}",
                                delta=None
                            )
                        
                        with res_col2:
                            st.metric(
                                label="Predicted Price",
                                value=f"${result['predicted_price']:,.2f}",
                                delta=f"-${result['savings']:,.2f}",
                                delta_color="inverse"
                            )
                        
                        with res_col3:
                            savings_percent = (result['savings'] / result['original_price']) * 100
                            st.metric(
                                label="You Save",
                                value=f"${result['savings']:,.2f}",
                                delta=f"{savings_percent:.1f}%"
                            )
                        
                        # Visual representation
                        st.subheader("Price Comparison")
                        prices = [result['original_price'], result['predicted_price']]
                        labels = ['Original Price', 'Predicted Price']
                        
                        fig = go.Figure(data=[
                            go.Bar(name='Price', x=labels, y=prices, 
                                  marker_color=['#FF4B4B', '#1F77B4'])
                        ])
                        fig.update_layout(title="Price Comparison Chart")
                        st.plotly_chart(fig, use_container_width=True)
                        
                    else:
                        st.error(f"❌ Prediction error: {result['message']}")
                else:
                    st.error("❌ Server connection error")
                    
            except requests.exceptions.ConnectionError:
                st.error("""
                ❌ Cannot connect to prediction server
                
                **Solution:**
                Make sure the API server is running:
                ```bash
                uvicorn 2_price_api:app --reload --port 8000
                ```
                """)

#--------------------------clustering------------------------------------
elif st.session_state.page == "🎯 Customer Clustering":
    st.markdown('<div class="main-header">🎯 Customer Clustering</div>', unsafe_allow_html=True)
    st.info("🔍 Cluster your products based on price, discounts, reviews and categories")
    
    with st.expander("📥 Add Products for Clustering", expanded=True):
        st.subheader("Add Products Data")
        
        # Input Data Format
        num_products = st.slider("Number of products to analyze", 1, 10, 6)
        
        products_data = []
        for i in range(num_products):
            st.markdown(f"**Product {i+1}**")
            col1, col2, col3, col4, col5 = st.columns(5)
            
            with col1:
                price = st.number_input(f"Price {i+1}", min_value=0.0, value=10000.0, key=f"price_{i}")
            with col2:
                discount = st.number_input(f"Discount {i+1}", 0, 90, 15, key=f"discount_{i}")
            with col3:
                reviews = st.number_input(f"Reviews {i+1}", 0, 1000, 200, key=f"reviews_{i}")
            with col4:
                official = st.selectbox(f"Official {i+1}", [1, 0], key=f"official_{i}")
            with col5:
                category = st.selectbox(f"Category {i+1}", 
                                      ["maison-cuisine", "informatique", "sport", "TV-high tech", "mode-female", "mode-male", "mode-kids", "beaute-sante", "video-games", "electromenager", "books"],
                                      key=f"category_{i}")           
                
            products_data.append({
                "price": price,
                "discount": discount,
                "review_count": reviews,
                "official_store": official,
                "category": category
            })
            
            
        cluster_btn = st.button("🎯 Cluster Products", type="primary")
        
    if cluster_btn:
        with st.spinner("🔄 Clustering products..."):
            try:
                # Send Data To API
                api_data = {"products": products_data}
                response = requests.post("http://localhost:8000/clustering", json=products_data[0])
                
                if response.status_code == 200:
                    result = response.json()
                    
                    if result["status"] == "success":
                        st.success(f"✅ Clustering completed! Found {result['clusters_found']} clusters")
                        
                        # Show Result
                        st.subheader("📊 Clustering Results")
                        
                        # Analyze Result
                        for cluster in result["cluster_analysis"]:
                            with st.container():
                                st.markdown(f"""
                                <div class="cluster-card">
                                    <h4>📦 Cluster {cluster['cluster_number']} - {cluster['products_count']} products</h4>
                                    <p>• Average Price: ${cluster['avg_price']:,.2f}</p>
                                    <p>• Average Discount: {cluster['avg_discount']:.1f}%</p>
                                    <p>• Average Reviews: {cluster['avg_reviews']:.0f}</p>
                                    <p>• Official Stores: {cluster['official_stores_count']}/{cluster['products_count']}</p>
                                    <p>• Categories: {', '.join(set(cluster['categories']))}</p>
                                </div>
                                """, unsafe_allow_html=True)
                                
                        # Show data on table
                        st.subheader("📋 Products with Cluster Assignments")
                        products_df = pd.DataFrame(result["products_with_clusters"])
                        st.dataframe(products_df, use_container_width=True)
                        
                        # Visualization
                        st.subheader("📈 Cluster Visualization")
                        
                        if len(products_df) > 0:
                            fig = px.scatter(products_df, 
                                           x='price', 
                                           y='discount',
                                           color='cluster',
                                           size='review_count',
                                           hover_data=['category'],
                                           title="Products Clustering - Price vs Discount")
                            st.plotly_chart(fig, use_container_width=True)
                            
                    else:
                        st.error(f"❌ Clustering error: {result['message']}")
                        
                else:
                    st.error("❌ Server error during clustering")
                    
            except Exception as e:
                st.error(f"❌ Connection error: {str(e)}")

#-----------------------------Analytics & Reports-------------------------------
elif st.session_state.page == "📊 Analytics & Reports":
    st.markdown('<div class="main-header">📊 Analytics & Reports</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Prediction History")
        # Sample data table
        sample_data = pd.DataFrame({
            'Date': ['2024-01-15', '2024-01-15', '2024-01-14', '2024-01-14'],
            'Product': ['Samsung Phone', 'iPhone', 'TV', 'Laptop'],
            'Original Price': [1500, 1200, 800, 1500],
            'Predicted Price': [1350, 1100, 720, 1400],
            'Savings': [150, 100, 80, 100]
        })
        st.dataframe(sample_data, use_container_width=True)
    
    with col2:
        st.subheader("Performance Metrics")
        st.metric("Total Predictions Made", "1,247")
        st.metric("Average Savings", "$89.50")
        st.metric("Most Popular Category", "Electronics")

#--------------------------system info---------------------------------
elif st.session_state.page == "⚙️ System Info":
    st.markdown('<div class="main-header">⚙️ System Information</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("System Status")
        st.success("✅ All systems operational")
        st.info("🟢 API Server: Running on port 8000")
        st.info("🟢 Frontend: Running on port 8501")
        st.info("🟢 Database: Connected")
        
        st.subheader("Model Information")
        st.write("**Active Models:**")
        st.write("- Price Prediction Model (Random Forest)")
        st.write("- Customer Clustering Model (Mmeans Clustering)")
    
    with col2:
        st.subheader("API Documentation")
        st.markdown("""
        **Available Endpoints:**
        - `POST /predict` - Price prediction
        - `GET /health` - System health check
        - `GET /docs` - Interactive API docs
        
        **Usage Example:**
        ```python
        import requests
        data = {
            "original_price": 1500,
            "discount": 10,
            "review_count": 4,
            "official_store": "1",
            "category": "Telephone",
            "top_brands": "samsung"
        }
        response = requests.post("http://localhost:8000/predict", json=data)
        ```
        """)

#----------------------------------Footer-------------------------------
st.markdown("---")
footer_col1, footer_col2, footer_col3 = st.columns(3)
with footer_col1:
    st.caption("🔄 Last updated: " + datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
with footer_col2:
    st.caption("📊 AI Analytics Dashboard v1.0")
with footer_col3:
    st.caption("🔧 Built with Streamlit & FastAPI")
