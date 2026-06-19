import pandas as pd
import numpy as np
import os

def build_recommender():
    # Define absolute paths
    base_dir = os.path.dirname(os.path.abspath(__file__))
    dataset_path = os.path.abspath(os.path.join(base_dir, "..", "Task1", "Cleaned_Sales_Dataset.csv"))
    
    print(f"Loading dataset from: {dataset_path}")
    if not os.path.exists(dataset_path):
        dataset_path = os.path.abspath(os.path.join(base_dir, "..", "Task3", "Cleaned_Sales_Dataset.csv"))
        print(f"Fallback loading from: {dataset_path}")
        
    df = pd.read_csv(dataset_path)
    
    # 1. Inspect product inventory in the dataset
    print(f"Unique products: {df['Product'].unique()}")
    print(f"Unique categories: {df['Category'].unique()}")
    
    # 2. Build User-Item Interaction Matrix
    # We use purchase frequency (number of times a customer bought a product) as the interaction score
    user_item_matrix = df.pivot_table(
        index='Customer_ID', 
        columns='Product', 
        values='Quantity', 
        aggfunc='sum', 
        fill_value=0
    )
    
    print(f"\nUser-Item Matrix shape: {user_item_matrix.shape}")
    
    # 3. Calculate Item Similarity Matrix (using Cosine Similarity)
    # To compute cosine similarity, we normalize columns, then compute dot product
    # We add a small epsilon to avoid division by zero
    eps = 1e-9
    norms = np.linalg.norm(user_item_matrix, axis=0)
    norms[norms == 0] = eps
    normalized_matrix = user_item_matrix / norms
    
    item_similarity = np.dot(normalized_matrix.T, normalized_matrix)
    item_similarity_df = pd.DataFrame(
        item_similarity, 
        index=user_item_matrix.columns, 
        columns=user_item_matrix.columns
    )
    
    # Save the item similarity matrix
    similarity_matrix_path = os.path.join(base_dir, "product_similarity_matrix.csv")
    item_similarity_df.to_csv(similarity_matrix_path)
    print(f"Saved product similarity matrix to: {similarity_matrix_path}")
    
    # 4. Generate recommendations for all customers
    # Score = User purchase vector dot-product Similarity matrix
    user_scores = np.dot(user_item_matrix.values, item_similarity_df.values)
    user_scores_df = pd.DataFrame(
        user_scores, 
        index=user_item_matrix.index, 
        columns=user_item_matrix.columns
    )
    
    # Mask products already purchased by customers (set score to -1)
    # This ensures we only recommend NEW products
    already_purchased_mask = (user_item_matrix > 0)
    user_scores_df[already_purchased_mask] = -1
    
    # Extract top recommendation per customer
    recommendations = []
    for customer_id in user_scores_df.index:
        scores = user_scores_df.loc[customer_id]
        best_product = scores.idxmax()
        best_score = scores.max()
        
        # If best_score is -1, it means the customer has bought all products (unlikely in large catalog, but handle it)
        if best_score == -1:
            best_product = "None (All products purchased)"
            
        recommendations.append({
            'Customer_ID': customer_id,
            'Recommended_Product': best_product,
            'Recommendation_Score': round(best_score, 4)
        })
        
    recommendations_df = pd.DataFrame(recommendations)
    
    # Save recommendations to file
    recommendations_path = os.path.join(base_dir, "product_recommendations.csv")
    recommendations_df.to_csv(recommendations_path, index=False)
    print(f"Saved generated customer recommendations to: {recommendations_path}")
    
    # 5. Output some sample insights for the logs
    print("\nSAMPLE PRODUCT RECOMMENDATIONS:")
    print(recommendations_df.head(10).to_string())
    
    # Print product similarities for top items (e.g., Laptops)
    print("\nTOP SIMILAR PRODUCTS FOR 'LAPTOP':")
    if 'Laptop' in item_similarity_df.columns:
        print(item_similarity_df['Laptop'].sort_values(ascending=False).head(5).to_string())
    else:
        # Fallback to whatever products exist
        first_col = item_similarity_df.columns[0]
        print(f"Similar items for '{first_col}':")
        print(item_similarity_df[first_col].sort_values(ascending=False).head(5).to_string())

if __name__ == "__main__":
    build_recommender()
