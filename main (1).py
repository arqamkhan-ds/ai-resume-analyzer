!pip install google-generativeai
!pip install google-generativeai pypdf

import google.generativeai as genai

genai.configure(api_key="AQ.Ab8RN6LlKmk7Bl_dxDIuiuuUtfQ3rBPLy-CP0fL1DQJpxDrwYQ")

model = genai.GenerativeModel("gemini-2.5-flash")
import os
os.environ["GEMINI_API_KEY"] = "AQ.Ab8RN6LlKmk7Bl_dxDIuiuuUtfQ3rBPLy-CP0fL1DQJpxDrwYQ"

def analyze_resume(resume, job_description, company_name):

    prompt = f"""
    Resume:
    {resume}

    Job Description:
    {job_description}

    Company:
    {company_name}

    Give:
    - Strengths
    - Weaknesses
    - Missing Skills
    - ATS Score (0-100)
    - Keywords Missing
    - Cover Letter
    """

    return model.generate_content(prompt).text

    from google.colab import files

uploaded = files.upload()

def extract_text_from_pdf(file_path):
    reader = PdfReader(file_path)
    text = ""

    for page in reader.pages:
        text += page.extract_text()

    return text


# uploaded file ka naam lo
resume_file = list(uploaded.keys())[0]

resume_text = extract_text_from_pdf(resume_file)

print("📄 Resume loaded successfully!\n")
print(resume_text[:1000])  # preview

job_description = input("📊 Job description paste karo:\n")

company_name = input("🏢 Company name likho:\n")

def analyze_career(resume, job_description, company_name):
    prompt = f"""
    Analyze the following:

    Resume:
    {resume}

    Job Description:
    {job_description}

    Company:
    {company_name}

    Provide:
    - Strengths
    - Weaknesses
    - Missing Skills
    - ATS Score (0-100)
    - Missing Keywords
    - Cover Letter
    """

    response = model.generate_content(prompt)
    return response.text

    result = analyze_career(resume, job_description, company_name)
print(result)

