
import streamlit as st
import base64
from openai import OpenAI


def ai_inspection():

    st.markdown("""
        <h1 style="text-align:center; color:#D4AF37;">
            BROTHERS AUTOMOTIVE
        </h1>
        <h3 style="text-align:center;">
            AI POWERED CAR INSPECTION
        </h3>
    """, unsafe_allow_html=True)

    st.write(
        "Upload your car photo. Our AI will analyze its visible "
        "condition and recommend suitable automotive services."
    )

    uploaded_file = st.file_uploader(
        "Upload Your Car Photo",
        type=["jpg", "jpeg", "png", "webp"]
    )

    inspection_type = st.selectbox(
        "Select Inspection Type",
        ["Exterior", "Interior", "Both"]
    )

    if uploaded_file is not None:

        st.image(
            uploaded_file,
            caption="Uploaded Car Image",
            use_container_width=True
        )

        if st.button("🔍 SCAN MY CAR", type="primary"):

            try:
                client = OpenAI(
                    api_key=st.secrets["OPENAI_API_KEY"]
                )

                image_data = base64.b64encode(
                    uploaded_file.getvalue()
                ).decode("utf-8")

                prompt = f"""
                You are an expert automotive visual inspection
                assistant for Brothers Automotive.

                Inspect this uploaded car photograph.

                Inspection type: {inspection_type}

                Analyze visible conditions such as:
                - Scratches
                - Dents
                - Paint damage
                - Faded paint
                - Dust and dirt
                - Interior stains
                - Seat and dashboard condition

                Recommend suitable services from:
                - Car Washing
                - Exterior Detailing
                - Interior Detailing
                - Paint Correction
                - Rubbing and Polishing
                - Ceramic Coating
                - Interior Deep Cleaning

                Give the report in these sections:

                1. Vehicle Observations
                2. Visible Problems
                3. Overall Visible Condition
                4. Recommended Services
                5. Reasons for Recommendations

                Only identify problems visible in the image.
                Do not invent damage or claim to detect hidden
                mechanical faults.
                If an area is not visible, mention that.
                """

                with st.spinner("AI is scanning your car..."):

                    response = client.responses.create(
                        model="gpt-4.1-mini",
                        input=[
                            {
                                "role": "user",
                                "content": [
                                    {
                                        "type": "input_text",
                                        "text": prompt
                                    },
                                    {
                                        "type": "input_image",
                                        "image_url": (
                                            f"data:{uploaded_file.type};"
                                            f"base64,{image_data}"
                                        )
                                    }
                                ]
                            }
                        ]
                    )

                st.success("Car Inspection Completed!")

                st.markdown("## 📋 AI Inspection Report")

                st.markdown(response.output_text)

                st.info(
                    "This AI report is based only on visible image "
                    "conditions. A physical inspection may be needed."
                )

            except Exception as e:
                st.error(f"Inspection Error: {e}")

