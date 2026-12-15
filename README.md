# Customer Segmentation Dashboard

An interactive data analytics project that uses **K-Means Clustering** to identify customer groups based on annual income and spending behavior.

**Live Demo:** [Customer Segmentation Dashboard](https://customer-segmentation-th83gpetcutnf8vya2fjjx.streamlit.app/)

**GitHub Repository:** [Customer-Segmentation](https://github.com/Herson0/Customer-Segmentation)

---

## Project Overview

Understanding customer behavior helps businesses develop effective marketing strategies and improve customer engagement.

This project analyzes customer demographic and spending data to identify meaningful customer segments using the K-Means clustering algorithm. An interactive Streamlit dashboard presents the results through visualizations, customer profiles, and analytical insights.

## Key Features

- Interactive customer analytics dashboard
- Customer segmentation using K-Means clustering
- Configurable number of clusters
- Customer profile analysis
- Annual income and spending score visualization
- Age and gender distribution analysis
- Individual customer exploration
- CSV data export functionality
- Automatic dataset download

## Machine Learning Approach

**Algorithm:** K-Means Clustering

The project uses two primary features for customer segmentation:

- Annual Income (k$)
- Spending Score (1–100)

The selected features are standardized using Scikit-learn before applying K-Means clustering. The resulting clusters represent different customer behavior patterns.

### Customer Segments

| Segment | Description |
|---|---|
| Premium Customers | Higher income and higher spending |
| Careful Spenders | Higher income with lower spending |
| Enthusiastic Shoppers | Lower income with higher spending |
| Budget Customers | Lower income and lower spending |

*Segment names are assigned based on the relative income and spending characteristics of each cluster.*

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations |
| Scikit-learn | Machine learning and clustering |
| Plotly | Interactive data visualization |
| Streamlit | Web application development |
| Git & GitHub | Version control and hosting |

## Dataset

**Dataset:** Mall Customers Dataset

The dataset contains 200 customer records with the following attributes:

- Customer ID
- Gender
- Age
- Annual Income (k$)
- Spending Score (1–100)

**Source:** [Mall Customer Dataset](https://github.com/rithwik00/Mall-Customer-Dataset)

The application automatically downloads the dataset during setup.

## Project Structure

```text
Customer-Segmentation/
│
├── data/
│   └── .gitkeep
│
├── app.py
├── download_dataset.py
├── requirements.txt
├── README.md
├── .gitignore
├── run_mac_linux.sh
└── run_windows.bat
```

## Installation and Setup

### Prerequisites

- Python 3.9 or later
- Git
- VS Code (recommended)

### 1. Clone the Repository

```bash
git clone https://github.com/Herson0/Customer-Segmentation.git
```

### 2. Navigate to the Project Directory

```bash
cd Customer-Segmentation
```

### 3. Run the Application

**For macOS / Linux:**

```bash
chmod +x run_mac_linux.sh
./run_mac_linux.sh
```

**For Windows:**

Run the following file:

```text
run_windows.bat
```

### 4. Manual Installation (Alternative)

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment:

```bash
# macOS / Linux
source .venv/bin/activate

# Windows
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Download the dataset:

```bash
python download_dataset.py
```

Launch the dashboard:

```bash
streamlit run app.py
```

The application will be available in your browser.

## Deployment

The dashboard is deployed using **Streamlit Community Cloud**.

**Live Application:** [Open Dashboard](https://customer-segmentation-th83gpetcutnf8vya2fjjx.streamlit.app/)

## Project Objectives

- Apply unsupervised machine learning to customer data.
- Identify meaningful customer behavior patterns.
- Visualize customer segments through interactive charts.
- Develop practical data analytics and machine learning skills.
- Present analytical results through a user-friendly dashboard.

## Author

**Herson P**

GitHub: [Herson0](https://github.com/Herson0)

---

*Developed using Python, Machine Learning, and Streamlit.*
