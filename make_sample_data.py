"""Generate a small SYNTHETIC ecommerce_data.csv sample.

The original transaction data for this project was never committed. This
generator creates 300 clearly synthetic orders (columns: customer_id,
order_id, price, quantity, purchase_date -- the schema the preprocessing
code expects) so the runnable core of the script (RFM features + KMeans
segmentation) can be executed and verified. The segments it produces are
meaningless; the file exists to exercise the code.
"""
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
n = 300
df = pd.DataFrame({
    "customer_id": rng.integers(1, 61, size=n),
    "order_id": np.arange(1000, 1000 + n),
    "price": np.round(rng.lognormal(mean=3.2, sigma=0.7, size=n), 2),
    "quantity": rng.integers(1, 5, size=n),
    "purchase_date": pd.to_datetime(
        rng.integers(1704067200, 1735689600, size=n), unit="s"
    ).date,
})
df.to_csv("ecommerce_data.csv", index=False)
print(f"Wrote ecommerce_data.csv ({n} synthetic orders)")
