import streamlit as st
import pandas as pd
import plotly.express as px
import PyPDF2
from Bio import SeqIO
import io

st.set_page_config(page_title="DNA & Document Visualizer", layout="wide")

st.title("🧬 DNA & Document Visualizer")
st.write("Upload DNA raw data (.fasta, .fastq), PDF, CSV, or TXT files for analysis and visualization.")

uploaded_file = st.file_uploader("Choose a file", type=["fasta", "fastq", "pdf", "csv", "txt"])

if uploaded_file is not None:
    file_extension = uploaded_file.name.split('.')[-1].lower()
    
    st.subheader(f"Analysis for: {uploaded_file.name}")
    
    if file_extension in ["fasta", "fastq"]:
        # DNA Data Processing
        try:
            # Use io.StringIO for text-based reading
            content = uploaded_file.getvalue().decode("utf-8")
            stringio = io.StringIO(content)
            records = list(SeqIO.parse(stringio, file_extension))
            
            if records:
                st.success(f"Successfully parsed {len(records)} DNA records.")
                
                # Selection for records
                record_ids = [r.id for r in records]
                selected_id = st.selectbox("Select Record to Analyze", record_ids)
                record = next(r for r in records if r.id == selected_id)
                
                col1, col2 = st.columns(2)
                with col1:
                    st.write(f"**ID:** {record.id}")
                    st.write(f"**Length:** {len(record.seq)} bp")
                    
                    # GC Content
                    seq_str = str(record.seq).upper()
                    gc_count = seq_str.count('G') + seq_str.count('C')
                    gc_content = (gc_count / len(seq_str)) * 100 if len(seq_str) > 0 else 0
                    st.metric("GC Content", f"{gc_content:.2f}%")
                
                with col2:
                    # Composition Chart
                    bases = ['A', 'C', 'G', 'T']
                    counts = [seq_str.count(b) for b in bases]
                    comp_df = pd.DataFrame({'Base': bases, 'Count': counts})
                    fig = px.pie(comp_df, values='Count', names='Base', title='Base Composition',
                               color_discrete_sequence=px.colors.qualitative.Pastel)
                    st.plotly_chart(fig, use_container_width=True)
                
                st.write("### Sequence Preview (First 500 bases)")
                st.code(seq_str[:500] + ("..." if len(seq_str) > 500 else ""))
            else:
                st.warning("No records found in the file.")
        except Exception as e:
            st.error(f"Error parsing DNA file: {e}")
            
    elif file_extension == "csv":
        try:
            df = pd.read_csv(uploaded_file)
            st.success("CSV loaded successfully!")
            
            tabs = st.tabs(["Data Preview", "Statistics", "Visualizations"])
            
            with tabs[0]:
                st.write("### Data Table")
                st.dataframe(df)
                
            with tabs[1]:
                st.write("### Summary Statistics")
                st.write(df.describe())
                
            with tabs[2]:
                numeric_cols = df.select_dtypes(include=['number']).columns.tolist()
                if len(numeric_cols) >= 2:
                    st.write("### Interactive Plot")
                    col_a, col_b = st.columns(2)
                    with col_a:
                        x_axis = st.selectbox("X-axis", numeric_cols, index=0)
                    with col_b:
                        y_axis = st.selectbox("Y-axis", numeric_cols, index=min(1, len(numeric_cols)-1))
                    
                    chart_type = st.radio("Chart Type", ["Scatter", "Line", "Bar"], horizontal=True)
                    
                    if chart_type == "Scatter":
                        fig = px.scatter(df, x=x_axis, y=y_axis, template="plotly_white")
                    elif chart_type == "Line":
                        fig = px.line(df, x=x_axis, y=y_axis, template="plotly_white")
                    else:
                        fig = px.bar(df, x=x_axis, y=y_axis, template="plotly_white")
                        
                    st.plotly_chart(fig, use_container_width=True)
                elif len(numeric_cols) == 1:
                    st.info("Histogram for the single numeric column:")
                    fig = px.histogram(df, x=numeric_cols[0])
                    st.plotly_chart(fig)
                else:
                    st.warning("Not enough numeric columns for charting.")
        except Exception as e:
            st.error(f"Error reading CSV: {e}")
            
    elif file_extension == "pdf":
        try:
            pdf_reader = PyPDF2.PdfReader(uploaded_file)
            st.success(f"PDF loaded! Total pages: {len(pdf_reader.pages)}")
            
            page_num = st.number_input("Select Page", min_value=1, max_value=len(pdf_reader.pages), value=1)
            text = pdf_reader.pages[page_num-1].extract_text()
            
            st.write(f"### Content of Page {page_num}")
            st.text_area("Extracted Text", text, height=400)
            
            if st.checkbox("Show full extraction (first 5000 chars)"):
                full_text = ""
                for p in pdf_reader.pages[:5]: # Limit for performance
                    full_text += p.extract_text() + "\n"
                st.text_area("Extended Content", full_text[:5000], height=300)
        except Exception as e:
            st.error(f"Error reading PDF: {e}")
            
    elif file_extension == "txt":
        try:
            text = uploaded_file.getvalue().decode("utf-8")
            st.success("Text file loaded!")
            st.metric("Character Count", len(text))
            st.metric("Word Count", len(text.split()))
            
            st.write("### File Content")
            st.text_area("Raw Text", text, height=400)
        except Exception as e:
            st.error(f"Error reading Text file: {e}")
