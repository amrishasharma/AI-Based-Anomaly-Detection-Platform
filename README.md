# AI-Driven Healthcare Anomaly Detection System

The AI-Driven Healthcare Anomaly Detection System is developed using Python 3.9 or above, which provides strong support for machine learning frameworks, real-time streaming libraries, and backend web development tools. A dedicated virtual environment is created to isolate project dependencies, ensuring reproducibility and avoiding conflicts with system-level packages.

## 1. Environment Setup

### Python Installation
Python is installed from the official Python website.
Installation is verified using the command:
```bash
python --version
```

### Virtual Environment Creation
A virtual environment is created inside the project directory and activated before running any scripts.

**To create the virtual environment:**
```bash
python -m venv venv
```

**To activate it (Windows):**
```cmd
venv\Scripts\activate
```

**To activate it (macOS/Linux):**
```bash
source venv/bin/activate
```

## 2. Dependency Installation
All required dependencies are installed using a centralized `requirements.txt` file. This ensures that the project can be easily set up on any system with minimal configuration effort.

Key dependencies include:
- `pandas`, `numpy` – data preprocessing and numerical computation
- `scikit-learn` – Isolation Forest model and preprocessing
- `tensorflow` / `keras` – Autoencoder model
- `kafka-python` – real-time streaming integration
- `psycopg2` – PostgreSQL database connectivity
- `flask` – backend APIs and dashboard
- `matplotlib` – visualization support

**To install the dependencies:**
```bash
pip install -r requirements.txt
```

## 3. Data Loading & Validation

The historical healthcare dataset containing patient vital signs is loaded to validate data integrity and structure before model training.

Validation checks include:
- Dataset shape and size
- Availability of vital sign features
- Absence of missing or corrupted values
- Consistency of numerical ranges
- Dataset preview (CSV opened OR Pandas `.head()` output)

**Example Code:**
```python
import pandas as pd

# Load dataset
df = pd.read_csv("../data/human_vital_signs_dataset_2024.csv")

# Basic inspection
df.head()
```

## 4. Project Structure

The project follows a clean, modular, and scalable directory structure to separate concerns such as data, models, streaming logic, backend services, and UI components.

```text
AI-Driven_Healthcare_Anomaly_Detection_System/
├── app/                  # Backend APIs and UI logic
├── data/                 # Raw and processed datasets
├── models/               # Trained ML models
├── notebooks/            # Jupyter notebooks for experimentation
├── utils/                # Helper functions
├── .gitignore            # Git ignore file
├── start_all.bat         # Batch script to start all services
├── start_consumer.bat    # Batch script to start consumer
├── start_kafka.bat       # Batch script to start Kafka
├── start_producer.bat    # Batch script to start producer
├── streaming_consumer_ml.py # Streaming processing script
├── venv/                 # Virtual environment
└── requirements.txt      # Project dependencies
```

## Outcome of Milestone 1
- **Python environment configured successfully**
- **All dependencies installed**
- **Dataset validated**
- **Project structure finalized**
