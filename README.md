**How this code was build**

You can build and push a complete Generative AI chatbot with OpenAI and a clean UI to GitHub in six straightforward steps.
For the fastest and cleanest UI setup without writing heavy frontend boilerplate, use Python and Streamlit.

Step 1: **Set Up Your Project & GitHub Repo**

1. Create a new repository on GitHub (e.g., openai-genai-chatbot) and initialize it with a .gitignore file (choose the Python template so your API keys stay hidden).
2. Clone the repository to your local machine and open the folder in your terminal
  
        :bash            
        git clone https://github.com
        cd openai-genai-chatbot
        Use code with caution.

Step 2: **Install Dependencies & Secure Your API Key**

1. Create a virtual environment and install the required libraries (openai, streamlit, and python-dotenv)
   
       :bash
       python -m venv venv
       source venv/bin/activate  # On Windows use: venv\Scripts\activate
       pip install openai streamlit python-dotenv
       Use code with caution.
3. Create a .env file in the root folder and add your OpenAI key

        :env
        OPENAI_API_KEY="sk-your-actual-api-key-here"
        Use code with caution.
        (Make sure .env is listed inside your .gitignore file so it never uploads to GitHub.)

Step 3: **Build the Backend & UI (app.py)**

Create a file named app.py. Streamlit provides native chat UI components (st.chat_message and st.chat_input) that handle bubbles, avatars, and scrolling automatically.

          python
          import os
          import streamlit as st
          from openai import OpenAI
          from dotenv import load_dotenv
          
          # 1. Load environment variables
          load_dotenv()
          client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
          
          # 2. Page & UI Design Configuration
          st.set_page_config(page_title="GenAI Assistant", page_icon="🤖", layout="centered")
          st.title("🤖 GenAI Chatbot")
          st.caption("Powered by OpenAI & Streamlit")
          
          # Sidebar for UI controls & customization
          with st.sidebar:
              st.header("Settings")
              model = st.selectbox("Model", ["gpt-4o-mini", "gpt-4o"])
              system_prompt = st.text_area(
                  "System Persona", 
                  value="You are a helpful, concise AI assistant."
              )
              if st.button("Clear Chat History"):
                  st.session_state.messages = []
                  st.rerun()
          
          # 3. Initialize Chat History in Session State
          if "messages" not in st.session_state:
              st.session_state.messages = []
          
          # 4. Render Previous Messages in the UI
          for message in st.session_state.messages:
              with st.chat_message(message["role"]):
                  st.markdown(message["content"])
          
          # 5. Handle User Input & Stream OpenAI Response
          if prompt := st.chat_input("Ask me anything..."):
              # Display user message
              st.session_state.messages.append({"role": "user", "content": prompt})
              with st.chat_message("user"):
                  st.markdown(prompt)
          
              # Generate & stream assistant response
              with st.chat_message("assistant"):
                  api_messages = [{"role": "system", "content": system_prompt}] + st.session_state.messages
                  
                  stream = client.chat.completions.create(
                      model=model,
                      messages=api_messages,
                      stream=True,
                  )
                  response = st.write_stream(stream)
                  
              st.session_state.messages.append({"role": "assistant", "content": response})
          Use code with caution.

Step 4: **Run & Test Locally**

Start the local web server to view your UI in the browser:

          bash
          streamlit run app.py
          Use code with caution.

Step 5: **Push Your Code to GitHub**

Save your dependencies into a requirements.txt file so others (or cloud hosts) can run your app, then push everything to GitHub:
         
          bash
          pip freeze > requirements.txt
          git add app.py requirements.txt
          git commit -m "Add OpenAI chatbot with Streamlit UI"
          git push origin main
          Use code with caution.

Step 6: **Optional Enhancements & Templates**

• Deploy for Free. Connect your GitHub repository to Streamlit Community Cloud and paste your OPENAI_API_KEY into the platform's Secrets settings to get a live shareable URL.
• Modern Web Stack Alternative. If you prefer React/Next.js with Tailwind CSS instead of Python, check out open-source starter templates like Customizable-AI-Chatbot on GitHub or Microsoft's Generative AI for Beginners repo.
