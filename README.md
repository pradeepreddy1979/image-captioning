# Image Captioning Application

An intelligent web application that automatically generates descriptive captions for images using advanced AI models. Upload an image or provide a URL, and the application will generate meaningful captions using the state-of-the-art BLIP (Bootstrapping Language-Image Pre-training) model.

## Features

✨ **Key Capabilities:**
- Upload images directly from your device
- Generate captions from image URLs
- Support for multiple image formats (JPG, PNG, JPEG)
- GPU acceleration support (automatically uses CUDA if available)
- Real-time caption generation
- Model caching for improved performance
- Clean and intuitive user interface

## Tech Stack

**Backend:**
- Python 3.x
- Streamlit - Interactive web framework
- PyTorch - Deep learning framework
- Transformers (Hugging Face) - Pre-trained models
- Pillow - Image processing
- Requests - HTTP library

**Models:**
- Salesforce/blip-image-captioning-base - Caption generation model

## Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)
- Optional: NVIDIA GPU with CUDA support (for faster processing)

### Setup Instructions

1. **Clone or download the repository**
   ```bash
   git clone <repository-url>
   cd image-captioning
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   # On Windows
   python -m venv venv
   venv\Scripts\activate
   
   # On macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   streamlit run app.py
   ```

The application will open in your default browser at `http://localhost:8501`

## Usage

### Uploading an Image
1. Click the **"Upload an Image"** section
2. Select an image file from your device (JPG, PNG, or JPEG)
3. Click the **"Generate Caption ✨"** button
4. Wait for the caption to be generated and displayed

### Using an Image URL
1. Paste an image URL in the **"Or enter an image URL:"** field
2. Click the **"Generate Caption ✨"** button
3. The caption will appear once processing is complete

## How It Works

The application uses the **BLIP (Bootstrapping Language-Image Pre-training)** model to understand images and generate accurate captions:

1. **Image Processing**: The uploaded or fetched image is converted to RGB format for compatibility
2. **Model Inference**: The image is processed through the BLIP model with optimized parameters:
   - Max caption length: 40 tokens
   - Beam search with 4 beams for better quality
   - Early stopping for efficiency
3. **GPU Optimization**: Automatically detects and uses GPU (CUDA) if available, otherwise falls back to CPU
4. **Caching**: The model is cached in memory for faster subsequent requests

## Requirements

See [requirements.txt](requirements.txt) for the complete list:
- streamlit==1.28.0
- transformers==4.40.0
- torch
- Pillow==10.0.0
- requests

## Performance Notes

- **First Run**: May take longer as the BLIP model downloads (~350 MB)
- **GPU Acceleration**: Recommended for faster caption generation
- **Model Caching**: Streamlit caches the model in memory for efficiency

## Troubleshooting

**Issue**: "Invalid URL or unable to fetch image"
- Ensure the URL is correct and accessible
- Check your internet connection

**Issue**: Slow caption generation
- First run downloads the model (~350 MB) - subsequent runs are faster
- Consider using a GPU-enabled machine for better performance

**Issue**: Memory errors
- Reduce the max_length parameter in the generate_caption function
- Close other applications to free up resources

## Future Enhancements

- Batch image processing
- Multiple caption generation
- Confidence scores for captions
- Image preprocessing options
- Caption customization (tone, style, length)

## License

This project uses pre-trained models from Hugging Face and Salesforce. Please refer to their respective licenses.

## Getting Help

If you encounter any issues:
1. Check the Streamlit documentation: https://docs.streamlit.io
2. Explore Hugging Face docs: https://huggingface.co/docs
3. Review PyTorch documentation: https://pytorch.org/docs

---

**Happy Captioning!** 🎉
