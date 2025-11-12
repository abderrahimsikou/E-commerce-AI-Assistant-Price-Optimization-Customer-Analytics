# Load Libraries
from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import numpy as np
import joblib

# Load Models
model_price      = joblib.load('models/price_prediction_model.pkl')  # Price Prediction Model
model_clustering = joblib.load('models/kmeans_clustering_model.pkl') # Kmeans Clustreing Model

# Create APP
app = FastAPI(title='Price Prediction API', version='1.0')

# ------------------Price Model Input Schema-------------------------
class PriceOredictionRequest(BaseModel):
    
    original_price: float
    discount: float
    review_count: int
    official_store: int
    category: str
    top_brands: str
    
# -------------------Clustering Model Input Schema-----------------------
class ClusteringOredictionRequest(BaseModel):
    price: float
    discount: float
    review_count: int
    official_store: int
    category: str

# Price Prediction
@app.post('/predict')
async def predict_price(request: PriceOredictionRequest):
    try:
        input_data = pd.DataFrame([{
            "original_price": request.original_price,
            "discount": request.discount,
            "review_count": request.review_count,
            "official_store": request.official_store,
            "category": request.category,
            "top_brands": request.top_brands
        }])
        
        predicted_price = model_price.predict(input_data)[0]
        
        return {
            "status": "success",
            "predicted_price": round(predicted_price, 2),
            "original_price": request.original_price,
            "savings": round(request.original_price - predicted_price, 2)
        }
        
    except Exception as e:
        return {
            "status" : "error",
            "message" : str(e)
        }

# Clustering 
@app.post("/clustering") 
async def Clustering(request: ClusteringOredictionRequest):
    try:
        input_data = pd.DataFrame([{
            "price": request.price,
            "discount": request.discount,
            "review_count": request.review_count,
            "official_store": request.official_store,
            "category": request.category
        }])   
        
        # Prediction
        clusters = model_clustering.predict(input_data)
        input_data['cluster'] = clusters
        
        # Analyze Result
        cluster_analysis = []
        for cluster_num in sorted(input_data['cluster'].unique()):
            cluster_data = input_data[input_data['cluster'] == cluster_num]
            
            cluster_info = {
                "cluster_number": int(cluster_num),
                "products_count": int(len(cluster_data)),
                "avg_price": float(cluster_data['price'].mean()),
                "avg_discount": float(cluster_data['discount'].mean()),
                "avg_reviews": float(cluster_data['review_count'].mean()),
                "official_stores_count": int(cluster_data['official_store'].sum()),
                "categories": cluster_data['category'].tolist()
            }
            cluster_analysis.append(cluster_info)
        
        return {
            "status" : "success",
            "total_products": len(input_data),
            "clusters_found": len(cluster_analysis),
            "cluster_analysis": cluster_analysis,
            "products_with_clusters": input_data.to_dict('records')
            
        }
    
    except Exception as error:
        return {
            "status" : "error",
            "message": str(error)
        }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
  