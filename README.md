# Student Attendance Analysis & Prediction System

## 🎓 AI-Powered College Project

A comprehensive web-based system for analyzing student attendance patterns and predicting at-risk students using machine learning algorithms.

---

## 📋 Table of Contents

- [Features](#features)
- [Tech Stack](#tech-stack)
- [Installation](#installation)
- [Usage](#usage)
- [CSV Format](#csv-format)
- [API Endpoints](#api-endpoints)
- [Machine Learning Model](#machine-learning-model)
- [Future Scope](#future-scope)
- [Screenshots](#screenshots)

---

## ✨ Features

### 1. **Homepage**
- Professional academic UI with gradient design
- Project overview and feature highlights
- Quick access to all modules
- Sample data loading option

### 2. **Dataset Upload**
- Drag-and-drop CSV file upload
- File format validation
- Success/error feedback
- Sample CSV download option

### 3. **Dataset Analysis**
- **Statistics Dashboard:**
  - Total students count
  - Average attendance percentage
  - High/Medium/Low attendance distribution
- **Visualizations:**
  - Pie chart for attendance distribution
  - Bar chart for department-wise statistics
- **Data Preview Table:**
  - Student details with attendance status
  - Color-coded risk indicators

### 4. **AI Attendance Prediction**
- **Machine Learning Model:**
  - Random Forest Classifier
  - Risk level prediction (HIGH/MEDIUM/LOW)
  - Probability scores for each prediction
- **Prediction Results:**
  - Sorted by risk probability
  - Color-coded risk indicators
  - Personalized recommendations
  - High-risk student alerts

### 5. **About Section**
- Project overview
- How ML helps in attendance prediction
- Technology stack details
- Future scope and enhancements

---

## 🛠️ Tech Stack

### Frontend
- **React 19** - UI Framework
- **TypeScript** - Type Safety
- **Tailwind CSS** - Styling
- **Recharts** - Data Visualization
- **PapaParse** - CSV Processing
- **Lucide React** - Icons

### Backend (Python/Flask)
- **Flask** - Web Framework
- **Pandas** - Data Processing
- **NumPy** - Numerical Computing
- **Scikit-learn** - Machine Learning
- **Flask-CORS** - Cross-Origin Support

### Machine Learning
- **Random Forest Classifier** - Primary Model
- **Logistic Regression** - Alternative Model
- **Label Encoding** - Categorical Variables
- **Train-Test Split** - Model Validation

---

## 🚀 Installation

### Frontend Setup

```bash
# Navigate to project root
cd project-folder

# Install dependencies
npm install

# Start development server
npm run dev

# Build for production
npm run build
```

### Backend Setup

```bash
# Navigate to backend folder
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run Flask server
python app.py
```

---

## 📖 Usage

### 1. **Start the Application**

```bash
# Terminal 1 - Frontend
npm run dev

# Terminal 2 - Backend (optional, for full-stack)
cd backend
python app.py
```

### 2. **Upload Attendance Data**

1. Navigate to the **Upload** page
2. Click "Select File" or drag-and-drop a CSV file
3. Wait for validation confirmation
4. Alternatively, click "Try Sample Data" for demo

### 3. **Analyze Data**

1. After upload, click "Analyze Data"
2. View statistics dashboard
3. Examine visualizations
4. Review data preview table

### 4. **Run Predictions**

1. Click "Run AI Prediction"
2. Wait for model training
3. Review prediction results
4. Check high-risk student alerts
5. Read recommendations for each student

---

## 📊 CSV Format

### Required Columns

| Column | Type | Description |
|--------|------|-------------|
| `id` | String/Int | Unique student identifier |
| `name` | String | Student full name |
| `rollNumber` | String | Roll number/ID |
| `attendance` | Float | Attendance percentage (0-100) |
| `totalDays` | Int | Total working days |
| `presentDays` | Int | Days present |
| `department` | String | Department name |
| `semester` | Int | Current semester |

### Sample CSV

```csv
id,name,rollNumber,attendance,totalDays,presentDays,department,semester
1,Rahul Sharma,CS001,92,100,92,Computer Science,3
2,Priya Patel,CS002,88,100,88,Computer Science,3
3,Amit Kumar,CS003,65,100,65,Computer Science,3
4,Sneha Singh,CS004,78,100,78,Computer Science,3
5,Rohan Gupta,CS005,45,100,45,Computer Science,3
```

---

## 🔌 API Endpoints

### Base URL: `http://localhost:5000`

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | API information |
| `/api/upload` | POST | Upload CSV file |
| `/api/analyze` | GET | Get analysis results |
| `/api/predict` | POST | Train model & predict |
| `/api/predictions` | GET | Get stored predictions |
| `/api/sample-csv` | GET | Download sample CSV |
| `/api/reset` | POST | Reset all data |

### Example API Calls

#### Upload File
```bash
curl -X POST -F "file=@attendance.csv" http://localhost:5000/api/upload
```

#### Get Analysis
```bash
curl http://localhost:5000/api/analyze
```

#### Run Prediction
```bash
curl -X POST http://localhost:5000/api/predict
```

---

## 🤖 Machine Learning Model

### Model Architecture

**Algorithm:** Random Forest Classifier

**Features:**
- Attendance percentage
- Total days
- Present days
- Department (encoded)
- Semester

**Target Variable:**
- Risk Level (0: LOW, 1: MEDIUM, 2: HIGH)

### Risk Classification

| Risk Level | Attendance Range | Action Required |
|------------|------------------|-----------------|
| **HIGH** | < 75% | Immediate intervention |
| **MEDIUM** | 75% - 84% | Monitor closely |
| **LOW** | ≥ 85% | Maintain pattern |

### Model Training Process

1. **Data Preprocessing:**
   - Handle missing values
   - Encode categorical variables
   - Create target variable

2. **Feature Selection:**
   - Select relevant features
   - Normalize/standardize if needed

3. **Model Training:**
   - Split data (80/20)
   - Train Random Forest
   - Validate accuracy

4. **Prediction:**
   - Generate risk predictions
   - Calculate probabilities
   - Provide recommendations

---

## 🔮 Future Scope

### 1. **AI Chatbot Integration**
- Intelligent Q&A system
- Attendance policy queries
- Personalized recommendations
- 24/7 student support

### 2. **Automated Alerts System**
- SMS notifications to students
- Email alerts to parents
- Faculty dashboard notifications
- Escalation workflows

### 3. **Real-time Attendance Tracking**
- Biometric system integration
- Mobile app for marking attendance
- GPS-based attendance
- QR code check-in system

### 4. **Advanced Analytics**
- Trend analysis over time
- Comparative reports
- Predictive analytics
- Performance correlations

### 5. **Multi-User Support**
- Role-based access control
- Admin dashboard
- Faculty portal
- Student self-service

### 6. **Integration Capabilities**
- LMS integration (Moodle, Blackboard)
- ERP system connectivity
- Calendar synchronization
- Report generation (PDF, Excel)

---

## 📸 Screenshots

### Homepage
- Professional gradient design
- Feature highlights
- Quick action buttons

### Upload Page
- Drag-and-drop interface
- Format guidelines
- Sample data option

### Analysis Dashboard
- Statistics cards
- Interactive charts
- Data preview table

### Prediction Results
- Risk summary cards
- High-risk alerts
- Detailed predictions table
- Probability indicators

---

## 👥 Team

**Student Attendance Analysis & Prediction System**  
*A Machine Learning College Project*

---

## 📄 License

This project is created for educational purposes as a college project.

---

## 🙏 Acknowledgments

- React Team for the amazing framework
- Flask contributors
- Scikit-learn community
- Tailwind CSS team

---

## 📞 Support

For questions or issues, please refer to the documentation or contact the development team.

---

**Built with ❤️ using React, Flask, and Machine Learning**
