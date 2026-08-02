import os
import requests
import streamlit as st
from dotenv import load_dotenv


load_dotenv()


API_URL = os.getenv(
    "API_URL",
    "http://127.0.0.1:8000"
)


st.set_page_config(
    page_title="Company Research Assistant",
    page_icon="🤖",
    layout="wide"
)


st.title("🤖 Company Research Assistant")

st.write(
    "AI-powered company research using Web Search, Crawling and LLM analysis."
)


# -------------------------
# Input Section
# -------------------------

company_query = st.text_input(
    "Enter Company Name or Website URL",
    placeholder="Example: Microsoft or https://microsoft.com"
)


model = st.selectbox(
    "Select AI Model",
    [
        "google/gemini-2.5-flash"
    ]
)


generate = st.button(
    "🚀 Generate Research Report"
)


# -------------------------
# API Call
# -------------------------

if generate:

    if not company_query:

        st.warning(
            "Please enter company name or website."
        )

    else:

        with st.spinner(
            "Researching company... This may take some time."
        ):

            try:

                response = requests.post(
                    f"{API_URL}/research",
                    json={
                        "query": company_query,
                        "model": model
                    },
                    timeout=300
                )


                if response.status_code == 200:

                    result = response.json()


                    if result.get("success"):

                        report = result["report"]


                        st.success(
                            "Research completed successfully!"
                        )


                        # -------------------------
                        # Company Info
                        # -------------------------

                        st.header(
                            report["company_name"]
                        )


                        st.write(
                            f"Website: {report['website']}"
                        )


                        # -------------------------
                        # Summary
                        # -------------------------

                        st.subheader(
                            "🏢 Company Summary"
                        )


                        st.write(
                            report["company_analysis"]
                            ["company_summary"]
                        )


                        # -------------------------
                        # Products
                        # -------------------------

                        st.subheader(
                            "🛠 Products & Services"
                        )


                        for item in report["company_analysis"]["products_services"]:

                            st.markdown(
                                f"- {item}"
                            )


                        # -------------------------
                        # Pain Points
                        # -------------------------

                        st.subheader(
                            "⚠️ Business Challenges"
                        )


                        for item in report["company_analysis"]["pain_points"]:

                            st.markdown(
                                f"- {item}"
                            )


                        # -------------------------
                        # Competitors
                        # -------------------------

                        st.subheader(
                            "🥊 Competitors"
                        )


                        for competitor in report["competitors"]:

                            st.markdown(
                                f"""
                                **{competitor['name']}**

                                {competitor['website']}
                                """
                            )


                        # -------------------------
                        # PDF Download
                        # -------------------------

                        pdf_path = report.get(
                            "pdf"
                        )


                        if pdf_path and os.path.exists(pdf_path):

                            with open(
                                pdf_path,
                                "rb"
                            ) as file:

                                st.download_button(
                                    label="Download PDF Report",
                                    data=file,
                                    file_name="company_report.pdf",
                                    mime="application/pdf"
                                )


                    else:

                        st.error(
                            result.get(
                                "message",
                                "Research failed"
                            )
                        )


                else:

                    st.error(
                        f"API Error: {response.status_code}"
                    )


            except Exception as e:

                st.error(
                    str(e)
                )