import streamlit as st
from transformers import BlipProcessor, BlipForConditionalGeneration
import torch
from PIL import Image
import requests
from io import BytesIO

@st.cache_resource
def load_model():
    processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
    model = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base")
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model.to(device)
    return model, processor, device

# Caption Generation Function
def generate_caption(image):
    model, processor, device = load_model()
    
    # Ensure image is in RGB mode
    if image.mode != "RGB":
        image = image.convert("RGB")
    
    # Set model to eval mode
    model.eval()
    
    # Process image with processor
    inputs = processor(image, return_tensors="pt").to(device)
    
    # Generate caption
    with torch.no_grad():
        output_ids = model.generate(
            **inputs,
            max_length=40,
            num_beams=4,
            early_stopping=True
        )
    
    caption = processor.decode(output_ids[0], skip_special_tokens=True)
    return caption

# Streamlit App UI
st.set_page_config(page_title="Image Captioning", layout="centered")
st.title(" Image Captioning")
st.write("Upload an image or provide an image URL to generate a caption.")

# File Upload
uploaded_file = st.file_uploader("Upload an Image", type=["jpg", "png", "jpeg"])

# URL Input
image_url = st.text_input("Or enter an image URL:")

image = None
if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image", width='stretch')
elif image_url:
    try:
        response = requests.get(image_url)
        image = Image.open(BytesIO(response.content))
        st.image(image, caption="Image from URL", width='stretch')
    except:
        st.error("Invalid URL or unable to fetch image.")

# Generate Caption
if image is not None:
    if st.button("Generate Caption ✨"):
        with st.spinner("Generating caption..."):
            caption = generate_caption(image)
        st.success("Caption: " + caption)
