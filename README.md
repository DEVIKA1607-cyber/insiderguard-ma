# 🔐 InsiderGuard AI

### Multi-Agent AI-Based Detection and Prevention of Insider Data Leakage through Abnormal User Behavior

InsiderGuard AI is an AI-powered cybersecurity prototype designed to identify potentially suspicious employee activities and assess insider data leakage risks using machine learning and rule-based analysis.

The system uses multiple specialized agents to collect employee activity data, analyze behavioral patterns, calculate risk scores, and generate security recommendations through an interactive dashboard.

## 🎯 Project Objectives

- Detect abnormal employee behavior.
- Identify potentially suspicious insider activities.
- Assess employee risk levels.
- Generate security alerts and recommendations.
- Provide an interactive security monitoring dashboard.

## 🏗️ System Architecture

The project consists of four specialized agents:

1. **Data Collection Agent** – Collects and validates employee activity data from CSV files.
2. **Behaviour Analysis Agent** – Uses the Isolation Forest algorithm to identify abnormal activity patterns.
3. **Risk Assessment Agent** – Calculates employee risk scores using rule-based conditions.
4. **Prevention Agent** – Generates security alerts and recommended actions based on assessed risk levels.

## ✨ Key Features

- AI-based abnormal behavior detection.
- Employee activity monitoring.
- Risk score calculation.
- Low, Medium and High risk classification.
- Security alert generation.
- Model performance evaluation.
- CSV data upload and validation.
- Interactive charts and reports.
- CSV report download.

## 🧰 Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Scikit-learn
- Plotly
- Isolation Forest
- HTML and CSS

## 📂 Project Structure

```text
Insider_Data_Leakage_Detection/
│
├── agents/
│   ├── data_agent.py
│   ├── behaviour_agent.py
│   ├── risk_agent.py
│   └── prevention_agent.py
│
├── data/
│   ├── employee_logs.csv
│   ├── normal_baseline.csv
│   └── evaluation_test.csv
│
├── app.py
├── evaluate_model.py
├── requirements.txt
├── style.css
├── system_architecture.md
└── README.md
```

## ⚙️ Installation and Execution

**Step 1: Clone the repository**

```bash
git clone https://github.com/DEVIKA1607-cyber/insiderguard-ma.git
```

**Step 2: Navigate to the project directory**

```bash
cd insiderguard-ma
```

**Step 3: Create a virtual environment**

```bash
python -m venv venv
```

**Step 4: Activate the virtual environment**

For Windows PowerShell:

```powershell
venv\Scripts\Activate.ps1
```

**Step 5: Install dependencies**

```bash
pip install -r requirements.txt
```

**Step 6: Run the application**

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal to access the dashboard.

## 📊 Model Evaluation

The prototype evaluates abnormal behavior detection using:

- Accuracy
- Precision
- Recall
- F1-score
- Confusion Matrix
- Classification Report

The current evaluation dataset is simulated and small. Its results are intended for academic demonstration and do not represent validated real-world detection performance.

## 🔒 Security Note

InsiderGuard AI is an academic prototype. Its prevention agent generates security recommendations; it does not directly block users or modify employee account permissions.

## 🚀 Future Enhancements

- Real-time employee activity monitoring.
- Advanced behavioral analytics.
- Integration with enterprise security systems.
- Automated incident reporting.
- Improved model evaluation using larger, representative datasets.

## 👩‍💻 Author

**Devika D**

B.E. Computer Science and Engineering (Cyber Security)

## 📌 Project

**InsiderGuard AI – AI-Powered Insider Threat Monitoring System**