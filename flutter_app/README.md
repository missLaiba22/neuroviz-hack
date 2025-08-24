# 🧠 Brain Tumor Analyzer - Flutter App

A mobile application for AI-powered brain tumor segmentation analysis using Flutter and FastAPI.

## 📱 Features

- **Dual Modality Analysis**: Upload FLAIR and T1CE MRI images
- **AI Segmentation**: Get comprehensive tumor analysis reports
- **Patient Information**: Optional patient details for report organization
- **Beautiful UI**: Modern Material Design 3 interface
- **Cross-Platform**: Works on Android and iOS
- **Cloud-Ready**: Connects to cloud-deployed FastAPI backend

## 🚀 Quick Start

### Prerequisites

- Flutter SDK (3.0.0 or higher)
- Android Studio / Xcode (for device testing)
- FastAPI backend running (local or cloud)

### Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd flutter_app
   ```

2. **Install dependencies**
   ```bash
   flutter pub get
   ```

3. **Configure API endpoint**
   ```dart
   // lib/utils/constants.dart
   class AppConstants {
     // For local development
     static const String apiBaseUrl = 'http://localhost:8000';
     
     // For cloud deployment
     // static const String apiBaseUrl = 'https://your-app.railway.app';
   }
   ```

4. **Run the app**
   ```bash
   # For Android
   flutter run
   
   # For iOS
   flutter run -d ios
   ```

## 🏗️ Project Structure

```
lib/
├── main.dart                 # App entry point
├── models/                   # Data models
│   └── analysis_result.dart  # API response models
├── screens/                  # App screens
│   ├── home_screen.dart      # Main analysis screen
│   └── result_screen.dart    # Results display screen
├── services/                 # API services
│   └── api_service.dart      # FastAPI communication
├── utils/                    # Utilities
│   └── constants.dart        # App constants
└── widgets/                  # Custom widgets
    ├── custom_button.dart    # Reusable button
    ├── image_upload_card.dart # Image upload UI
    └── patient_info_card.dart # Patient info form
```

## 📸 Screenshots

### Home Screen
- Upload FLAIR and T1CE images
- Enter optional patient information
- Generate comprehensive analysis report

### Result Screen
- Segmentation visualization
- Quantitative measurements
- Tissue composition analysis
- Medical disclaimers
- Report summary

## 🔧 Configuration

### API Endpoints

The app communicates with these FastAPI endpoints:

- `GET /health` - Health check
- `POST /generate_comprehensive_report` - Generate analysis report

### Image Requirements

- **Format**: JPG, JPEG, PNG, BMP
- **Size**: Up to 10MB per image
- **Resolution**: Will be resized to 128x128 for processing
- **Channels**: Converted to grayscale for analysis

## 🚀 Building for Production

### Android APK
```bash
flutter build apk --release
# Output: build/app/outputs/flutter-apk/app-release.apk
```

### Android App Bundle
```bash
flutter build appbundle --release
# Output: build/app/outputs/bundle/release/app-release.aab
```

### iOS
```bash
flutter build ios --release
# Open ios/Runner.xcworkspace in Xcode
```

## ☁️ Cloud Deployment

1. **Deploy FastAPI backend** to Railway/Render (see main DEPLOYMENT_GUIDE.md)
2. **Update API URL** in `constants.dart`
3. **Build and distribute** Flutter app

## 🧪 Testing

### Unit Tests
```bash
flutter test
```

### Integration Tests
```bash
flutter test integration_test/
```

### Manual Testing
1. Start FastAPI backend
2. Run Flutter app
3. Upload test images
4. Verify report generation

## 🐛 Troubleshooting

### Common Issues

1. **API Connection Failed**
   - Check if FastAPI backend is running
   - Verify API URL in constants.dart
   - Check network connectivity

2. **Image Upload Fails**
   - Ensure images are valid format
   - Check file size limits
   - Verify camera/gallery permissions

3. **Report Generation Error**
   - Check backend logs
   - Verify model is loaded
   - Check image format compatibility

### Debug Mode
```bash
flutter run --debug
# Check console for detailed error messages
```

## 📱 Permissions

The app requires these permissions:

- **Camera**: For taking photos
- **Storage**: For accessing gallery images
- **Internet**: For API communication

## 🔒 Security

- API communication uses HTTPS in production
- Patient information is optional and local
- No sensitive data is stored permanently
- Medical disclaimers are prominently displayed

## 📄 License

This project is for educational and research purposes. Medical applications require proper validation and regulatory approval.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📞 Support

For issues and questions:
- Check the troubleshooting section
- Review FastAPI backend logs
- Open an issue in the repository

---

**🎉 Happy Brain Tumor Analysis!** 🧠✨
