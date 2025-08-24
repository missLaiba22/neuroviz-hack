# 🧠 Brain Tumor AI Analyzer

> **Built for NeuroViz 3-Day Hackathon** 🚀

AI-powered brain tumor segmentation and analysis tool built with Flutter frontend and FastAPI backend. This project was developed during the **NeuroViz Hackathon** - a 3-day intensive hackathon focused on AI applications in neuroscience and medical imaging.

## 🏆 Hackathon Project

**Event:** NeuroViz 3-Day Hackathon  
**Duration:** 3 Days  
**Focus:** AI in Healthcare & Medical Imaging  
**Category:** Medical AI / Computer Vision  

## ✨ Features

### 🔬 AI-Powered Analysis
- **Dual Modality Processing**: FLAIR and T1CE MRI image analysis
- **U-Net Segmentation**: Advanced deep learning model for tumor detection
- **Real-time Processing**: Fast inference with comprehensive reporting
- **Quantitative Metrics**: Tumor coverage, pixel counts, and confidence scores

### 📱 Cross-Platform Application
- **Flutter Web**: Accessible via any web browser
- **Mobile App**: Native Android experience
- **Responsive Design**: Optimized for all screen sizes
- **Professional UI**: Modern, intuitive interface

### 🚀 Backend Infrastructure
- **FastAPI**: High-performance Python web framework
- **TensorFlow/Keras**: State-of-the-art ML framework
- **RESTful API**: Clean, documented endpoints
- **Real-time Processing**: Instant analysis results

## 🛠️ Tech Stack

### Frontend
- **Flutter 3.x** - Cross-platform UI framework
- **Dart** - Programming language
- **Material Design 3** - Modern UI components

### Backend
- **FastAPI** - High-performance web framework
- **Python 3.8+** - Core programming language
- **TensorFlow 2.x** - Machine learning framework
- **Uvicorn** - ASGI server

### AI/ML
- **U-Net Architecture** - Medical image segmentation
- **Keras** - High-level neural network API
- **OpenCV** - Image processing
- **NumPy** - Numerical computing



## 📱 Screenshots

> *Screenshots will be added here showing the app interface*

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Flutter 3.x
- Git

### Backend Setup

1. **Clone the repository**
```bash
git clone https://github.com/missLaiba22/neuroviz-hack.git
cd brain-tumor-analyzer
```

2. **Install Python dependencies**
```bash
pip install -r requirements.txt
```

3. **Run FastAPI server**
```bash
# For local development
python app.py

# For network access (mobile testing)
python app.py --host 0.0.0.0 --port 8000
```

4. **Access API documentation**
```
http://localhost:8000/docs
```

### Flutter App Setup

1. **Navigate to Flutter app**
```bash
cd flutter_app
```

2. **Install dependencies**
```bash
flutter pub get
```

3. **Run the application**
```bash
# Web
flutter run -d chrome

# Mobile (connect device first)
flutter run -d [device-id]
```

## 🌐 API Endpoints

### Core Endpoints
- `POST /predict` - Tumor segmentation analysis
- `POST /generate_comprehensive_report` - Full analysis report
- `GET /health` - API health check
- `GET /docs` - Interactive API documentation

### Request Format
```json
{
  "flair_file": "FLAIR_MRI_IMAGE",
  "t1ce_file": "T1CE_MRI_IMAGE",
  "patient_name": "John Doe",
  "patient_age": 45,
  "patient_gender": "Male"
}
```

### Response Format
```json
{
  "comprehensive_report": {
    "ai_segmentation_results": {
      "segmentation_findings": {
        "tumor_present": true,
        "segmentation_confidence": "95.2%"
      },
      "quantitative_measurements": {
        "tumor_coverage_percentage": 12.5
      }
    },
    "visualization": {
      "segmentation_map": "base64_encoded_image"
    }
  }
}
```













## 🤝 Contributing

This project was developed during the NeuroViz Hackathon. For contributions:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📄 License

**MIT License** - See [LICENSE](LICENSE) file for details.

## 👥 Team

**Developed by:** [Your Name]  
**Role:** Full Stack Developer & AI Engineer  
**Hackathon:** NeuroViz 3-Day Hackathon  
**Duration:** 3 Days  

## 🙏 Acknowledgments

- **NeuroViz Hackathon** organizers and mentors
- **Medical imaging community** for datasets and research
- **Flutter and FastAPI** communities for excellent frameworks
- **Open source contributors** who made this possible

## 📞 Contact

- **GitHub:** [@YOUR_USERNAME](https://github.com/YOUR_USERNAME)
- **Email:** your.email@example.com
- **LinkedIn:** [Your LinkedIn](https://linkedin.com/in/yourprofile)



---

> **Built with ❤️ during NeuroViz Hackathon**  
> *Empowering healthcare through AI innovation*
