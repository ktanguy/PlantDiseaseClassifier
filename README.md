# 🌿 Plant Disease Classifier (MLOps Assignment)

This project is a web-based application that identifies plant leaf diseases using deep learning. It allows users to upload plant images and get predictions, retrain the model with new data, and monitor performance metrics.

## 📌 Features

✅ **Image Prediction** – Upload a plant leaf and get its disease classification  
✅ **Model Retraining** – Upload new training data to update the model  
✅ **Model Evaluation** – View accuracy, precision, recall, and F1-score  
✅ **Streamlit Dashboard** – User-friendly interface with charts and insights  
✅ **FastAPI Backend** – Handles retraining and model API logic  
✅ **Locust Load Testing** – Simulates traffic on the prediction endpoint  
✅ **Deployment-Ready** – Designed for Render, Railway, or local testing

---

## 🖼️ Live Demo

📹 **Video Demo Link**: * https://www.youtube.com/watch?v=d5QsdlzHGBo *  
📎 **Model File (Google Drive)**: [Download model_retrained.h5](https://drive.google.com/file/d/1cOLmx5dQKGlPh7ku9lo6jnlxCXe0yESw/view?usp=sharing)  
📁 **GitHub Repo**: *[Insert your repo link]*

---

## 🔧 Tech Stack

- **Frontend**: Streamlit  
- **Backend**: FastAPI  
- **Model**: TensorFlow/Keras CNN  
- **Load Testing**: Locust  
- **Data**: Custom plant disease image dataset  

---

## 🚀 How to Run Locally

### 🔁 Backend (FastAPI)
```bash
cd api
uvicorn main:app --reload --port 8001
