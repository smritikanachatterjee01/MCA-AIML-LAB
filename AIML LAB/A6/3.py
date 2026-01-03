# Import necessary libraries
import pandas as pd
from mlxtend.frequent_patterns import apriori, association_rules

# Sample dataset (transactions)
dataset = [
    ['Milk', 'Bread', 'Butter'],
    ['Bread', 'Butter', 'Jam'],
    ['Milk', 'Bread'],
    ['Milk', 'Bread', 'Butter', 'Jam'],
    ['Bread', 'Butter'],
]

# Convert the dataset into a one-hot encoded DataFrame
all_items = sorted(set(item for transaction in dataset for item in transaction))
encoded_vals = []

for transaction in dataset:
    encoded_row = {item: (item in transaction) for item in all_items}
    encoded_vals.append(encoded_row)

df = pd.DataFrame(encoded_vals)
print("One-hot Encoded Dataset:")
print(df, "\n")

# Apply Apriori algorithm
frequent_itemsets = apriori(df, min_support=0.6, use_colnames=True)
print("Frequent Itemsets (support >= 0.6):")
print(frequent_itemsets, "\n")

# Generate association rules
rules = association_rules(frequent_itemsets, metric="confidence", min_threshold=0.7)
print("Association Rules (confidence >= 0.7):")
print(rules[['antecedents', 'consequents', 'support', 'confidence', 'lift']], "\n")
