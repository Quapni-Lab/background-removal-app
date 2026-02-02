
import streamlit as st
import onnxruntime as ort
import cv2
import numpy as np
from PIL import Image
import io

# Function to load the ONNX model
@st.cache_resource
def load_model(model_path):
    """Loads the ONNX model and returns an inference session."""
    return ort.InferenceSession(model_path, providers=["CPUExecutionProvider"])

# Function to preprocess the image
def preprocess(image_bytes, size=(320, 320)):
    """
    Preprocesses the uploaded image bytes for the U2Net model.
    - Reads image bytes
    - Converts to RGB
    - Resizes
    - Normalizes
    - Transposes dimensions (HWC to CHW)
    - Adds a batch dimension
    """
    # Convert bytes to a numpy array
    nparr = np.frombuffer(image_bytes, np.uint8)
    img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    original_size = img.shape[:2] # height, width

    img_resized = cv2.resize(img, size)
    img_resized = img_resized.astype(np.float32) / 255.0
    
    # Transpose from (Height, Width, Channels) to (Channels, Height, Width)
    img_resized = np.transpose(img_resized, (2, 0, 1))
    
    # Add a batch dimension
    img_resized = np.expand_dims(img_resized, axis=0)

    return img_resized, original_size

# Function to postprocess the model output
def postprocess(pred, original_size, original_image_bytes):
    """
    Postprocesses the model's prediction to create a transparent background image.
    - Extracts the mask
    - Normalizes and scales the mask
    - Resizes mask to original image size
    - Applies the mask to the alpha channel of the original image
    """
    # Extract the mask (it's the first output, first batch, first channel)
    mask = pred[0, 0]

    # Normalize the mask to be in the range [0, 1]
    mask = (mask - mask.min()) / (mask.max() - mask.min())
    
    # Scale to [0, 255] and convert to an 8-bit unsigned integer
    mask = (mask * 255).astype(np.uint8)

    # Resize the mask back to the original image dimensions
    mask_resized = cv2.resize(mask, (original_size[1], original_size[0]))

    # Open the original image using Pillow to handle RGBA
    original_image = Image.open(io.BytesIO(original_image_bytes)).convert("RGBA")
    
    # Apply the mask to the alpha channel
    img_np = np.array(original_image)
    img_np[:, :, 3] = mask_resized  # Set the alpha channel

    # Convert the numpy array back to a Pillow image
    result_image = Image.fromarray(img_np)
    
    return result_image

# --- Streamlit App ---

st.set_page_config(layout="wide", page_title="圖片背景去除工具")
st.title("U2-Net 圖片背景去除工具")
st.write("上傳一張圖片，此應用程式將會自動去除背景。基於 U2-Net 模型。")

# --- Model and File Upload ---

MODEL_PATH = "u2netp.onnx"
try:
    session = load_model(MODEL_PATH)
    st.success(f"成功載入模型 '{MODEL_PATH}'")
except Exception as e:
    st.error(f"載入模型時發生錯誤: {e}")
    st.stop()
    
uploaded_file = st.file_uploader("選擇一張圖片...", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    # Read the uploaded image file as bytes
    image_bytes = uploaded_file.getvalue()
    
    col1, col2 = st.columns(2)

    with col1:
        st.header("原始圖片")
        st.image(image_bytes, use_container_width=True)

    with st.spinner("處理中..."):
        # --- Run Inference ---
        input_name = session.get_inputs()[0].name
        preprocessed_image, original_size = preprocess(image_bytes)
        
        outputs = session.run(None, {input_name: preprocessed_image})
        pred = outputs[0]

        # --- Post-process and Display ---
        result_image = postprocess(pred, original_size, image_bytes)

        with col2:
            st.header("背景已去除")
            st.image(result_image, use_container_width=True)

        # --- Download Button ---
        # Convert the result image to bytes for downloading
        buf = io.BytesIO()
        result_image.save(buf, format="PNG")
        byte_im = buf.getvalue()

        st.download_button(
            label="下載結果",
            data=byte_im,
            file_name="output.png",
            mime="image/png"
        )
