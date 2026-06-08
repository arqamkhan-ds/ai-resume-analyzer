
import google.generativeai as genai

genai.configure(api_key="AQ.Ab8RN6LlKmk7Bl_dxDIuiuuUtfQ3rBPLy-CP0fL1DQJpxDrwYQ")

model = genai.GenerativeModel("gemini-1.5-flash")

def analyze_career(resume, job_description, company_name):

    prompt = f"""
    Resume:
    {resume}

    Job:
    {job_description}

    Company:
    {company_name}

    Give ATS score, missing skills, cover letter.
    """

    return model.generate_content(prompt).text


resume = input("Resume: ")
job_description = input("Job Description: ")
company_name = input("Company: ")

print(analyze_career(resume, job_description, company_name))
