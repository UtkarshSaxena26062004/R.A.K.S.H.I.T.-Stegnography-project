import streamlit as st
from stegano import lsb
from PIL import Image
import io

st.set_page_config(page_title="Image Steganography", page_icon="🔒")

st.title("🔒 Image Steganography App")
st.write("Hide secret messages inside images using **LSB Steganography**")

# Upload section
st.sidebar.header("📂 Upload Image")
uploaded_file = st.sidebar.file_uploader("Choose an image (PNG/JPG)", type=["png", "jpg", "jpeg"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image", use_column_width=True)

    # Mode selection
    option = st.radio("Choose an option:", ["Hide Message", "Reveal Message"])

    if option == "Hide Message":
        secret_message = st.text_area("Enter secret message to hide:")
        if st.button("Encrypt & Download"):
            if secret_message.strip() == "":
                st.warning("⚠️ Please enter a message before hiding.")
            else:
                # Hide message
                secret = lsb.hide(uploaded_file, secret_message)

                # Save to bytes for download
                buffer = io.BytesIO()
                secret.save(buffer, format="PNG")
                buffer.seek(0)

                st.success("✅ Message hidden successfully!")
                st.download_button(
                    label="⬇️ Download Hidden Image",
                    data=buffer,
                    file_name="hidden.png",
                    mime="image/png"
                )

    elif option == "Reveal Message":
        if st.button("Reveal"):
            try:
                clear_message = lsb.reveal(uploaded_file)
                if clear_message:
                    st.success(f"🔓 Hidden message found: \n\n**{clear_message}**")
                else:
                    st.warning("⚠️ No hidden message found in this image.")
            except Exception as e:
                st.error(f"❌ Error: {e}")

