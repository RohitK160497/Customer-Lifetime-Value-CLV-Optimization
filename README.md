Customer Lifetime Value (CLV) Optimization Project

🎯 Project Overview
This project demonstrates a senior-level business analysis approach to optimizing a company's marketing strategy by focusing on customer lifetime value (CLV). The goal was to move beyond a one-size-fits-all approach and use data to identify, understand, and provide actionable recommendations for distinct customer segments.

📈 Key Findings & Business Impact
By applying a data-driven methodology, the project successfully segmented the customer base into four strategic groups, enabling a targeted and highly efficient marketing plan. 

The key insights include:

Champions (Segment 0): This is the most valuable and engaged customer segment, with the highest spending and recent purchase activity. These customers are the core of the business and a top priority for retention.

High-Value, Hibernating (Segment 3): These customers were once top spenders but have become inactive. They represent a significant opportunity for re-engagement with targeted "win-back" campaigns.

Low-Value, Newcomers (Segment 2): This segment consists of newer customers with low spending but high web activity, indicating an opportunity to convert them into loyal, high-value buyers through a structured onboarding journey.

The At-Risk (Segment 1): This segment has low spending and has not made a recent purchase. They are at risk of churning, and resources should be strategically allocated to them through low-cost, automated campaigns.

📊 Methodology
The analysis followed a structured data science workflow:

Data Sourcing & Cleaning: The project began with a raw marketing campaign dataset. It was cleaned using Python's pandas library to handle missing values (e.g., imputing median income) and standardize data types.

Feature Engineering: To prepare for customer segmentation, new features were engineered, including:

Total_Spend (Monetary value)

Total_Purchases (Frequency)

Recency (Already provided)

Exploratory Data Analysis (EDA): Visualizations were created to explore the relationships between key metrics like income, spending, and education level.

Distribution of Total Spending

Spending vs. Income

Spending by Education Level

Customer Segmentation: K-Means clustering was applied to the scaled RFM data to identify distinct customer groups. The optimal number of clusters was determined using the Elbow Method.

🛠️ Technologies & Tools
Python: The core programming language for the analysis.

Pandas: Used for data manipulation, cleaning, and feature engineering.

Scikit-learn: Applied for data preprocessing (StandardScaler) and clustering (KMeans).

Matplotlib & Seaborn: Utilized for creating professional data visualizations.
