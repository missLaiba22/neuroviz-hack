from fastapi import FastAPI, File, UploadFile, HTTPException, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import tensorflow as tf
import numpy as np
import cv2
from PIL import Image
import io
import base64
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import os
from typing import List
import json
import datetime
import requests
import nibabel as nib
from skimage.transform import resize

# Initialize FastAPI app
app = FastAPI(
    title="Brain Tumor Segmentation API",
    description="AI-powered brain tumor segmentation using U-Net model",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure this properly for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global model variable
MODEL = None
IMG_SIZE = 128
VOLUME_SLICES = 100
VOLUME_START_AT = 22

# Class names for segmentation
SEGMENT_CLASSES = {
    0: 'NOT tumor',
    1: 'NECROTIC/CORE', 
    2: 'EDEMA',
    3: 'ENHANCING'
}

def download_model_from_cloud():
    """Download model from cloud storage if MODEL_URL is set"""
    model_url = os.getenv('MODEL_URL')
    if model_url and model_url != 'local':
        try:
            print(f"Downloading model from: {model_url}")
            response = requests.get(model_url, timeout=300)  # 5 minute timeout
            response.raise_for_status()
            
            with open('brain_tumor_model.h5', 'wb') as f:
                f.write(response.content)
            print("✅ Model downloaded successfully from cloud")
            return True
        except Exception as e:
            print(f"❌ Failed to download model from cloud: {e}")
            return False
    return True

def load_model():
    """Load the brain tumor segmentation model"""
    global MODEL
    try:
        # Try to download from cloud first if MODEL_URL is set
        if not download_model_from_cloud():
            print("⚠️ Cloud download failed, trying local model...")
        
        # Load the model with compatibility mode
        MODEL = tf.keras.models.load_model("brain_tumor_model.h5", compile=False)
        print("✅ Brain tumor model loaded successfully")
        return True
    except Exception as e:
        print(f"❌ Error loading model: {e}")
        return False



def create_segmentation_visualization(segmentation: np.ndarray) -> str:
    """Create a visualization of the segmentation result and return as base64 string"""
    try:
        # Get the predicted class for each pixel
        predicted_classes = np.argmax(segmentation[0], axis=-1)
        
        # Create custom colormap for segmentation classes
        colors = ['#000000', '#FF0000', '#00FF00', '#0000FF']  # Black, Red, Green, Blue
        cmap = matplotlib.colors.ListedColormap(colors)
        
        # Create the plot
        plt.figure(figsize=(8, 8))
        plt.imshow(predicted_classes, cmap=cmap, vmin=0, vmax=3)
        plt.title('Brain Tumor Segmentation Result')
        plt.colorbar(ticks=[0, 1, 2, 3], label='Tumor Classes')
        plt.axis('off')
        
        # Save plot to bytes
        img_buffer = io.BytesIO()
        plt.savefig(img_buffer, format='png', bbox_inches='tight', dpi=150)
        img_buffer.seek(0)
        plt.close()
        
        # Convert to base64
        img_base64 = base64.b64encode(img_buffer.getvalue()).decode()
        return img_base64
        
    except Exception as e:
        print(f"Error creating visualization: {e}")
        return ""

def analyze_segmentation(segmentation: np.ndarray) -> dict:
    """Analyze the segmentation results and return factual statistics from U-Net model"""
    try:
        predicted_classes = np.argmax(segmentation[0], axis=-1)
        
        # Count pixels for each class
        class_counts = {}
        total_pixels = predicted_classes.size
        
        for class_id, class_name in SEGMENT_CLASSES.items():
            count = np.sum(predicted_classes == class_id)
            percentage = (count / total_pixels) * 100
            class_counts[class_name] = {
                "pixel_count": int(count),
                "percentage": round(percentage, 2)
            }
        
        # Calculate total tumor pixels (sum of tumor classes)
        tumor_pixels = sum([
            class_counts[class_name]["pixel_count"]
            for class_name in ["NECROTIC/CORE", "EDEMA", "ENHANCING"]
        ])
        
        tumor_percentage = (tumor_pixels / total_pixels) * 100
        
        # Determine if tumor is present
        tumor_present = tumor_pixels > 0
        
        # Return only factual data from model
        factual_analysis = {
            "tumor_detected": tumor_present,
            "class_distribution": class_counts,
            "total_pixels": total_pixels,
            "tumor_summary": {
                "total_tumor_pixels": int(tumor_pixels),
                "tumor_coverage_percentage": round(tumor_percentage, 2),
                "normal_tissue_percentage": round(class_counts["NOT tumor"]["percentage"], 2)
            }
        }
        
        return factual_analysis
        
    except Exception as e:
        print(f"Error analyzing segmentation: {e}")
        return {}

def generate_segmentation_summary(analysis_data: dict) -> dict:
    """Generate factual summary of segmentation results for healthcare professionals"""
    try:
        tumor_detected = analysis_data.get("tumor_detected", False)
        class_distribution = analysis_data.get("class_distribution", {})
        
        # Create factual summary without medical assumptions
        summary = {
            "segmentation_findings": {
                "tumor_present": tumor_detected,
                "total_image_pixels": analysis_data.get("total_pixels", 0),
                "segmentation_confidence": "AI-powered segmentation (U-Net model)"
            },
            "tissue_composition": class_distribution,
            "quantitative_measurements": {
                "tumor_pixel_count": analysis_data.get("tumor_summary", {}).get("total_tumor_pixels", 0),
                "tumor_coverage_percentage": analysis_data.get("tumor_summary", {}).get("tumor_coverage_percentage", 0),
                "normal_tissue_percentage": analysis_data.get("tumor_summary", {}).get("normal_tissue_percentage", 0)
            },
            "model_notes": {
                "input_modalities": "FLAIR + T1CE MRI sequences",
                "segmentation_classes": "4-class tumor segmentation (NOT tumor, NECROTIC/CORE, EDEMA, ENHANCING)",
                "image_resolution": "128x128 pixels (resized from original)",
                "processing_note": "Results should be reviewed by qualified healthcare professionals"
            }
        }
        
        return summary
        
    except Exception as e:
        print(f"Error generating segmentation summary: {e}")
        return {}

@app.on_event("startup")
async def startup_event():
    """Load model on startup"""
    print("🚀 Starting Brain Tumor Segmentation API...")
    success = load_model()
    if not success:
        print("⚠️ Warning: Model could not be loaded. API will not function properly.")
    else:
        print("🎯 API ready for brain tumor segmentation!")

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Brain Tumor Segmentation API",
        "status": "running",
        "model_loaded": MODEL is not None
    }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "model_loaded": MODEL is not None,
        "model_path": "brain_tumor_model.h5"
    }

@app.post("/predict")
async def predict_dual_modality_segmentation(
    flair_file: UploadFile = File(..., description="FLAIR image"),
    t1ce_file: UploadFile = File(..., description="T1CE image")
):
    """Predict brain tumor segmentation from separate FLAIR and T1CE images"""
    if MODEL is None:
        raise HTTPException(status_code=500, detail="Model not loaded")
    
    # Validate file types - more robust validation
    def is_valid_image_file(file: UploadFile) -> bool:
        # Check content type first
        if file.content_type and file.content_type.startswith('image/'):
            return True
        
        # Check file extension as fallback
        if file.filename:
            valid_extensions = ['.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.tif']
            return any(file.filename.lower().endswith(ext) for ext in valid_extensions)
        
        return False
    
    if not is_valid_image_file(flair_file) or not is_valid_image_file(t1ce_file):
        raise HTTPException(status_code=400, detail="Both files must be images. Supported formats: JPG, PNG, BMP, TIFF")
    
    try:
        # Read both images
        flair_data = await flair_file.read()
        t1ce_data = await t1ce_file.read()
        
        # Convert to PIL Images
        flair_img = Image.open(io.BytesIO(flair_data))
        t1ce_img = Image.open(io.BytesIO(t1ce_data))
        
        # Convert to grayscale if needed
        if flair_img.mode != 'L':
            flair_img = flair_img.convert('L')
        if t1ce_img.mode != 'L':
            t1ce_img = t1ce_img.convert('L')
        
        # Resize both images
        flair_img = flair_img.resize((IMG_SIZE, IMG_SIZE))
        t1ce_img = t1ce_img.resize((IMG_SIZE, IMG_SIZE))
        
        # Convert to numpy arrays and normalize
        flair_array = np.array(flair_img, dtype=np.float32) / 255.0
        t1ce_array = np.array(t1ce_img, dtype=np.float32) / 255.0
        
        # Stack as dual-channel input: [FLAIR, T1CE]
        dual_channel = np.stack([flair_array, t1ce_array], axis=-1)
        dual_channel = np.expand_dims(dual_channel, axis=0)
        
        # Make prediction
        segmentation = MODEL.predict(dual_channel, verbose=0)
        
        # Create visualization
        visualization = create_segmentation_visualization(segmentation)
        
        # Analyze results
        analysis = analyze_segmentation(segmentation)
        
        # Generate factual summary for healthcare professionals
        segmentation_summary = generate_segmentation_summary(analysis)
        
        return {
            "success": True,
            "segmentation_visualization": visualization,
            "analysis": analysis,
            "segmentation_summary": segmentation_summary,
            "input_shape": dual_channel.shape,
            "output_shape": segmentation.shape,
            "note": "Dual-modality input (FLAIR + T1CE) processed correctly. Results require medical interpretation."
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction error: {str(e)}")

@app.post("/generate_comprehensive_report")
async def generate_comprehensive_report(
    flair_file: UploadFile = File(..., description="FLAIR image"),
    t1ce_file: UploadFile = File(..., description="T1CE image"),
    patient_name: str = Form(default=""),
    patient_age: int = Form(default=0),
    patient_gender: str = Form(default="")
):
    """Generate comprehensive brain tumor analysis report"""
    if MODEL is None:
        raise HTTPException(status_code=500, detail="Model not loaded")
    
    try:
        # Construct patient info dictionary
        patient_info = {
            "name": patient_name,
            "age": patient_age,
            "gender": patient_gender
        }
        
        # Process images and get segmentation
        result = await predict_dual_modality_segmentation(flair_file, t1ce_file)
        
        # Extract data
        analysis = result["analysis"]
        segmentation_summary = result["segmentation_summary"]
        visualization = result["segmentation_visualization"]
        
        # Generate factual report for healthcare professionals
        comprehensive_report = {
            "report_metadata": {
                "generated_at": str(datetime.datetime.now()),
                "model_version": "1.0.0",
                "analysis_type": "Brain Tumor Segmentation (U-Net)",
                "modalities": ["FLAIR", "T1CE"],
                "disclaimer": "This report contains AI-generated segmentation results that require medical interpretation by qualified healthcare professionals."
            },
            "patient_information": patient_info,
            "ai_segmentation_results": {
                "segmentation_findings": segmentation_summary["segmentation_findings"],
                "tissue_composition": segmentation_summary["tissue_composition"],
                "quantitative_measurements": segmentation_summary["quantitative_measurements"]
            },
            "model_technical_details": segmentation_summary["model_notes"],
            "visualization": {
                "segmentation_map": visualization,
                "color_legend": {
                    "Black": "Normal brain tissue",
                    "Red": "Necrotic/Core tumor tissue", 
                    "Green": "Edema (brain swelling)",
                    "Blue": "Enhancing tumor tissue"
                }
            },
            "processing_details": {
                "input_shape": result["input_shape"],
                "output_shape": result["output_shape"],
                "processing_notes": result["note"]
            },
            "medical_disclaimer": {
                "important_note": "This AI segmentation is a diagnostic aid only. All findings must be reviewed and interpreted by qualified medical professionals.",
                "clinical_decision": "Clinical decisions should not be based solely on this AI analysis.",
                "follow_up": "Consult with healthcare providers for proper medical interpretation and treatment planning."
            }
        }
        
        return {
            "success": True,
            "comprehensive_report": comprehensive_report,
            "report_summary": {
                "tumor_status": "DETECTED" if analysis["tumor_detected"] else "NOT DETECTED",
                "tumor_coverage": f"{analysis['tumor_summary']['tumor_coverage_percentage']}% of image area",
                "segmentation_confidence": "AI-powered (U-Net model)",
                "medical_review_required": "Yes - Results need medical interpretation"
            }
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Report generation error: {str(e)}")

@app.get("/model_info")
async def get_model_info():
    """Get information about the loaded model"""
    if MODEL is None:
        raise HTTPException(status_code=500, detail="Model not loaded")
    
    return {
        "model_type": "U-Net",
        "input_shape": MODEL.input_shape,
        "output_shape": MODEL.output_shape,
        "total_parameters": MODEL.count_params(),
        "segmentation_classes": SEGMENT_CLASSES,
        "image_size": IMG_SIZE
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
