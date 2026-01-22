import pandas as pd
from mlxtend.frequent_patterns import apriori, association_rules
from mlxtend.preprocessing import TransactionEncoder

# -----------------------------
# DATA TRANSAKSI
# -----------------------------
transactions = [
    ['Rice', 'Sugar', 'Oil'],
    ['Rice', 'Oil'],
    ['Sugar', 'Milk'],
    ['Rice', 'Sugar', 'Milk', 'Oil'],
    ['Rice', 'Milk']
]

# -----------------------------
# TRANSFORMASI ONE-HOT ENCODING
# -----------------------------
encoder = TransactionEncoder()
encoded_data = encoder.fit(transactions).transform(transactions)

basket_df = pd.DataFrame(
    encoded_data,
    columns=encoder.columns_
)

# -----------------------------
# MENCARI FREQUENT ITEMSET
# -----------------------------
frequent_sets = apriori(
    basket_df,
    min_support=0.4,
    use_colnames=True
).sort_values(by='support', ascending=False)

# -----------------------------
# MEMBENTUK ATURAN ASOSIASI
# -----------------------------
assoc_rules = association_rules(
    frequent_sets,
    metric='confidence',
    min_threshold=0.7
)

# Filter aturan yang kuat
strong_rules = assoc_rules[
    assoc_rules['lift'] > 1
].sort_values(by='confidence', ascending=False)

# -----------------------------
# OUTPUT
# -----------------------------
print("===== MARKET BASKET ANALYSIS (APRIORI) =====")

print("\nFrequent Itemsets:")
print(frequent_sets[['itemsets', 'support']])

print("\nAssociation Rules (Strong Rules):")
print(
    strong_rules[
        ['antecedents', 'consequents', 'support', 'confidence', 'lift']
    ]
)
