# 🏡 Flat Price Prediction App

An interactive machine-learning web app that estimates a flat's price using **Area (sq. ft.)** and **Number of Bedrooms**. The model in the project notebook is a **Linear Regression** model, and the app is built with **Streamlit**.

## ✨ Features

- Clean, responsive Streamlit interface.
- Takes flat area and bedroom count as inputs.
- Loads the pre-trained model from `room_price.joblib`.
- Displays the estimated flat price in **Lakhs**.
- Includes basic model and prediction information.

## 🧠 Project workflow

1. Read the cleaned housing dataset.
2. Separate the input columns (`Area_sqft`, `Bedrooms`) and target (`Price_Lakhs`).
3. Split the data into training and testing sets.
4. Train a Linear Regression model.
5. Evaluate the model using RMSE and R² score.
6. Save the trained model using Joblib.
7. Load the saved model in Streamlit and make predictions from user inputs.

## 📁 Project structure

Keep these files in the same project folder:

```text
Flat-Price-Prediction/
│
├── app.py
├── README.md
├── requirements.txt
├── room_price.joblib
├── 01_house_prices_clean.csv
└── Flat_Price_Priction.ipynb
```

> **Important:** `room_price.joblib` is the trained model file expected by the app. The notebook's final code cell saves the model with this exact filename. Run that cell and put the generated file in the project root. The app will show a clear message if the model file is missing.

## ⚙️ Run locally

### 1. Clone your GitHub repository

```bash
git clone https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
cd YOUR-REPOSITORY
```

### 2. Create and activate a virtual environment (recommended)

**Windows:**

```bash
python -m venv venv
venv\Scripts\activate
```

**macOS / Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Add the dumped model

Run the final cell in `Flat_Price_Priction.ipynb`:

```python
import joblib
joblib.dump(model, "room_price.joblib")
```

Place `room_price.joblib` in the same folder as `app.py`.

### 5. Start the Streamlit app

```bash
streamlit run app.py
```

The app will open in your browser, usually at `http://localhost:8501`.

## ☁️ Deploy on Streamlit Community Cloud

1. Push `app.py`, `requirements.txt`, `README.md`, and `room_price.joblib` to your GitHub repository.
2. Open [Streamlit Community Cloud](https://share.streamlit.io/).
3. Sign in with GitHub and select **Create app**.
4. Choose your repository, branch, and `app.py` as the main file.
5. Select **Deploy**.

Make sure `room_price.joblib` is committed to the repository and is available at the same level as `app.py`. If the model is too large for GitHub, use Git LFS or an appropriate model-hosting option and update the loading code.

## 🛠️ Tech stack

- Python
- Pandas
- Scikit-learn
- Joblib
- Streamlit

## 📌 Input and target columns

| Column | Purpose |
|---|---|
| `Area_sqft` | Flat area in square feet |
| `Bedrooms` | Number of bedrooms |
| `Price_Lakhs` | Target value predicted by the model |

## ⚠️ Disclaimer

The prediction is an estimate learned from the available dataset. It is not a certified property valuation. Real-world prices may also depend on location, building age, amenities, floor, connectivity, and market conditions.
