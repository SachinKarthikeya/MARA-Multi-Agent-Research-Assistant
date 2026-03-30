import streamlit as st 

from research_agent import research
from analysis_agent import analysis
from writer_agent import write
from pdf_format import generate_pdf
from docx_format import generate_docx

st.set_page_config(page_title="Multi-Agent Research Assistant")

st.title("📄 MARA - Multi-Agent Research Assistant")
st.write("Enter a topic you want to research and let our agents generate a comprehensive report for you!")

topic = st.text_input("Enter your research topic here:")

if "report" not in st.session_state:
    st.session_state.report = None
if "research_data" not in st.session_state:
    st.session_state.research_data = None

if st.button("Generate Report"):
    if not topic.strip():
        st.warning("Please enter a valid topic.")
    else:
        with st.spinner("Conducting research..."):
            research_data = research(topic)
        
        with st.spinner("Analyzing data..."):
            analysis_result = analysis(research_data)
        
        with st.spinner("Writing report..."):
            report = write(analysis_result)

        st.session_state.report = report
        st.session_state.research_data = research_data

if st.session_state.report:
    st.subheader("Generated Report")
    st.write(st.session_state.report)

    st.subheader("Sources")
    st.write(st.session_state.research_data)

    pdf_file = generate_pdf(st.session_state.report, topic)

    st.download_button(
        label="Download as PDF",
        data=pdf_file,
        file_name=f"{topic if topic else 'report'}.pdf",
        mime="application/pdf"
    )

    docx_file = generate_docx(st.session_state.report, topic)

    st.download_button(
        label="Download as Word Document",
        data=docx_file,
        file_name=f"{topic if topic else 'report'}.docx",
        mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
    )