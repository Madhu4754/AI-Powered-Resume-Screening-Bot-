from flask import Flask, render_template, request
import openai
import os
from dotenv import load_dotenv

load_dotenv()

openai.api_key = os.getenv("OPENAI_API_KEY")

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    resume = request.form['resume']
    job_desc = request.form['job_desc']

    prompt = f"Given the resume below, determine how well it matches the job description. Provide a fit percentage and short summary.\n\nResume:\n{resume}\n\nJob Description:\n{job_desc}"

    response = openai.Completion.create(
        engine="text-davinci-003",
        prompt=prompt,
        max_tokens=250
    )

    result = response.choices[0].text.strip()
    return render_template('index.html', result=result, resume=resume, job_desc=job_desc)

if __name__ == '__main__':
    app.run(debug=True)
