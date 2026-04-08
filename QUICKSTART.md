# Quick Start Guide

## Student Attendance Analysis & Prediction System

Get up and running in 5 minutes! 🚀

---

## ⚡ Option 1: Frontend Only (Recommended for Demo)

### Step 1: Install Dependencies
```bash
npm install
```

### Step 2: Start Development Server
```bash
npm run dev
```

### Step 3: Open Browser
Navigate to `http://localhost:5173`

### Step 4: Try Sample Data
1. Click "Try Sample Data" on homepage
2. Click "Analyze Data"
3. Click "Run AI Prediction"
4. View results!

**✅ Done! No backend required for demo.**

---

## 🐍 Option 2: Full Stack (Frontend + Backend)

### Frontend Setup
```bash
# Install and run frontend
npm install
npm run dev
```

### Backend Setup
```bash
# Navigate to backend
cd backend

# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate
# Activate (Linux/Mac)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run server
python app.py
```

### Access Application
- Frontend: `http://localhost:5173`
- Backend API: `http://localhost:5000`

---

## 📊 How to Use

### 1. Upload Data
```
Upload Page → Select CSV File → Wait for Success Message
```

**CSV Format:**
```csv
id,name,rollNumber,attendance,totalDays,presentDays,department,semester
1,John Doe,CS001,85,100,85,Computer Science,3
```

### 2. Analyze
```
Analysis Page → View Statistics → Check Charts → Review Table
```

### 3. Predict
```
Prediction Page → Run AI Model → View Risk Levels → Read Recommendations
```

---

## 🎯 Key Features to Try

### ✅ Sample Data
- Click "Try Sample Data" on homepage
- Instant demo with 30 student records

### ✅ Analysis Dashboard
- View attendance statistics
- Interactive pie chart
- Department comparison

### ✅ AI Predictions
- Machine learning risk assessment
- Probability scores
- Personalized recommendations

### ✅ High-Risk Alerts
- Red alerts for critical cases
- Priority sorting
- Action items

---

## 📋 Sample CSV Format

Create a file `attendance.csv`:

```csv
id,name,rollNumber,attendance,totalDays,presentDays,department,semester
1,Rahul Sharma,CS001,92,100,92,Computer Science,3
2,Priya Patel,CS002,88,100,88,Computer Science,3
3,Amit Kumar,CS003,65,100,65,Computer Science,3
4,Sneha Singh,CS004,78,100,78,Computer Science,3
5,Rohan Gupta,CS005,45,100,45,Computer Science,3
```

**Minimum Required Column:** `attendance`

---

## 🔧 Troubleshooting

### Frontend Issues

**Problem:** `npm install` fails
```bash
# Clear cache and retry
npm cache clean --force
npm install
```

**Problem:** Port already in use
```bash
# Kill process on port 5173 (Linux/Mac)
lsof -ti:5173 | xargs kill
# Or use different port
npm run dev -- --port 3000
```

### Backend Issues

**Problem:** Module not found
```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

**Problem:** Port 5000 in use
```python
# Change port in app.py
app.run(debug=True, port=5001)
```

---

## 📱 Navigation Guide

| Page | URL Path | Purpose |
|------|----------|---------|
| Home | `/` | Overview & Quick Actions |
| Upload | Upload Button | Upload CSV Files |
| Analysis | Analysis Button | View Statistics & Charts |
| Prediction | Prediction Button | AI Predictions |
| About | About Button | Project Information |

---

## 🎨 Understanding Risk Levels

| Level | Color | Attendance | Action |
|-------|-------|------------|--------|
| **HIGH** | 🔴 Red | < 75% | Immediate Intervention |
| **MEDIUM** | 🟡 Yellow | 75-84% | Monitor Closely |
| **LOW** | 🟢 Green | ≥ 85% | Maintain Pattern |

---

## 📊 Interpreting Predictions

### Probability Score
- **90-100%**: Very confident prediction
- **70-89%**: Confident prediction
- **50-69%**: Moderate confidence
- **< 50%**: Low confidence

### Recommendations
- **Critical**: Immediate action required
- **Warning**: Send notification
- **Caution**: Monitor and support
- **Good**: Continue current pattern

---

## 🚀 Production Build

### Build Frontend
```bash
npm run build
```

### Serve Production Files
```bash
npm run preview
```

### Deploy Backend
```bash
# Install gunicorn
pip install gunicorn

# Run with gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

---

## 📞 Need Help?

1. Check `README.md` for detailed documentation
2. Review `PROJECT_DOCUMENTATION.md` for complete guide
3. Check `backend/README.md` for API details
4. Test with sample CSV first

---

## ✅ Checklist for Demo

- [ ] Frontend running (`npm run dev`)
- [ ] Backend running (`python app.py`)
- [ ] Sample data loaded
- [ ] Analysis completed
- [ ] Predictions generated
- [ ] High-risk alerts visible
- [ ] Recommendations displayed

---

## 🎓 Presentation Tips

### For College Demo:

1. **Start with Homepage**
   - Explain project objective
   - Show professional UI

2. **Upload Sample Data**
   - Demonstrate easy upload
   - Show validation

3. **Run Analysis**
   - Highlight statistics
   - Explain charts

4. **Generate Predictions**
   - Show ML in action
   - Explain risk levels
   - Discuss recommendations

5. **Show About Page**
   - Explain technology
   - Discuss future scope

---

**Ready to go! Happy analyzing! 🎉**
