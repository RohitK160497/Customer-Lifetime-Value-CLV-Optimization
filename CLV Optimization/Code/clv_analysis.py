import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Set a style for the plots for better aesthetics
sns.set_style("whitegrid")

# Load the cleaned dataset
df = pd.read_csv('cleaned_marketing_campaign.csv')

#Insight 1: Customer Spending Distribution
 # Created a histogram to visualize the distribution of Total_Spend
plt.figure(figsize=(10, 6))
sns.histplot(df['Total_Spend'], bins=50, kde=True, color='purple')
plt.title('Distribution of Total Customer Spending')
plt.xlabel('Total Spending')
plt.ylabel('Number of Customers')
plt.show()

#Insight 2: Relationship Between Income and Spending
# Created a scatter plot of Income vs. Total_Spend
plt.figure(figsize=(10, 6))
sns.scatterplot(x='Income', y='Total_Spend', data=df, alpha=0.6, color='darkgreen')
plt.title('Total Spending vs. Income')
plt.xlabel('Customer Income')
plt.ylabel('Total Spending')
plt.show()

#Insight 3: Spending by Education Level
# Calculate the average spending for each education level
education_spend = df.groupby('Education')['Total_Spend'].mean().sort_values(ascending=False)

# Create a bar chart
plt.figure(figsize=(12, 7))
sns.barplot(x=education_spend.index, y=education_spend.values, palette='viridis')
plt.title('Average Total Spending by Education Level')
plt.xlabel('Education Level')
plt.ylabel('Average Total Spending')
plt.show()