import streamlit as st
import numpy as np
import pandas as pd
from PIL import Image
import random

# -------------------------------
# Page Configuration
# -------------------------------
st.set_page_config(
    page_title="Automated Fruit Classification - ",
    page_icon="🍎",
    layout="wide"
)

# -------------------------------
# Sidebar
# -------------------------------
st.sidebar.title("🍏 Fruit Classifier")
st.sidebar.markdown("""
**Project:** Automated Fruit Sorting  
**Mode:** UI Demo (Mock Predictions)  
""")

# -------------------------------
# Title
# -------------------------------
st.title("🍎 Automated Fruit Classification System -- CNN")
st.markdown(
    """
Upload **multiple fruit images** and click **Submit** to get predictions.
"""
)

st.divider()

# -------------------------------
# Dummy Class Names
# -------------------------------
class_names = ["Apple", "Banana", "Orange", "Grapes", "Mango"]

# -------------------------------
# File Uploader
# -------------------------------
uploaded_files = st.file_uploader(
    "📤 Upload fruit images",
    type=["jpg", "jpeg", "png"],
    accept_multiple_files=True
)

# -------------------------------
# SUBMIT BUTTON
# -------------------------------
submit = st.button("🚀 Submit & Predict")

# -------------------------------
# Prediction Section (only after submit)
# -------------------------------
if submit:
    if not uploaded_files:
        st.warning("⚠️ Please upload at least one image before submitting.")
    else:
        st.subheader("🔍 Prediction Results")

        results = []
        cols = st.columns(3)

        for idx, file in enumerate(uploaded_files):
            image = Image.open(file).convert("RGB")

            # MOCK prediction
            predicted_class = random.choice(class_names)
            confidence = random.uniform(90, 99)

            results.append({
                "Image Name": file.name,
                "Predicted Fruit": predicted_class,
                "Confidence (%)": round(confidence, 2)
            })

            with cols[idx % 3]:
                st.image(image, use_container_width=True)
                st.success(f"🍓 {predicted_class}")
                st.progress(int(confidence))
                st.caption(f"Confidence: {confidence:.2f}%")

        # -------------------------------
        # Results Table
        # -------------------------------
        st.divider()
        st.subheader("📊 Summary Table")

        df = pd.DataFrame(results)
        st.dataframe(df, use_container_width=True)

        # -------------------------------
        # Download Results
        # -------------------------------
        csv = df.to_csv(index=False).encode("utf-8")
        st.download_button(
            label="⬇️ Download Results as CSV",
            data=csv,
            file_name="fruit_predictions.csv",
            mime="text/csv"
        )
