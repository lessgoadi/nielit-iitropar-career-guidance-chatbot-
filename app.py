import os
import google.generativeai as genai
import gradio as gr

# Set up Google API key from environment variable
API_KEY = os.getenv("GOOGLE_API_KEY")
if not API_KEY:
    raise ValueError("GOOGLE_API_KEY not set. Add it in Hugging Face Space Secrets.")

# Configure the Google Generative AI client
genai.configure(api_key=API_KEY)

def generate_career_plan(education, skills, internships, interests):
    prompt = (
        f"You are a highly knowledgeable career advisor. Create a detailed, actionable career plan "
        f"tailored to the following user inputs:\n"
        f"- Engineering Education: {education}\n"
        f"- Skills: {skills}\n"
        f"- Internships/Experience: {internships}\n"
        f"- Interests: {interests}\n\n"
        f"Structure the plan as follows:\n"
        f"1. Short-term steps:\n"
        f"   a. Immediate actions (0–3 months)\n"
        f"   b. Mid-term steps (5–8 months)\n"
        f"   c. Longer short-term (1–2 years)\n"
        f"2. Long-term steps (3–5 years)\n"
        f"3. Job roles to target\n"
        f"4. Skills to learn\n"
        f"5. Resources\n"
        f"Ensure the plan is concise, practical, and directly reflects the user's inputs."
    )

    try:
        model = genai.GenerativeModel("gemini-1.0-pro")  # ✅ FIX
        response = model.generate_content(prompt)

        if not response.text:
            return "No response generated. Please try again."
        return response.text

    except Exception as e:
        return f"Error: {e}"

    

# Gradio interface without Career Goals
with gr.Blocks(title="Career Guidance Chatbot") as demo:
    gr.Markdown("# Career Guidance Chatbot")
    gr.Markdown("Enter your details to get a personalized career plan powered by Google Gemini. Response :Wait For 10 Secs..")
    
    with gr.Row():
        with gr.Column():
            education = gr.Textbox(label="Engineering Education (e.g., Computer Science, Mechanical)")
            skills = gr.Textbox(label="Skills (e.g., Python, CAD, project management)")
            internships = gr.Textbox(label="Internships/Experience (e.g., 3 months at XYZ Corp)")
            interests = gr.Textbox(label="Interests (e.g., AI, robotics, sustainable energy)")
            submit_btn = gr.Button("Generate Career Plan")
        
        with gr.Column():
            output = gr.Markdown(label="Your Career Plan")
    
    submit_btn.click(
        fn=generate_career_plan,
        inputs=[education, skills, internships, interests],
        outputs=output
    )

# Launch the app
demo.launch() 
