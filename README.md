📄 Text Summarization API – Documentation
📌 Overview
This project is a text summarization REST API built with FastAPI that uses Google Gemini API to generate concise summaries of user-provided text.
It is lightweight, easy to deploy, and comes with interactive API docs.
________________________________________
🏗 Technical Architecture
Workflow:
1.	Client sends a POST request with the text to summarize.
2.	FastAPI app validates the request using Pydantic and constructs a prompt for Gemini API.
3.	Gemini API generates a summary and sends it back as JSON.
4.	FastAPI app returns the summarized text to the client.
Architecture Diagram:
 
________________________________________
📂 Project Structure
text-summarization-app/
│
├── app.py                 # Main FastAPI application
├── requirements.txt       # Python dependencies
├── README.md              # Documentation (this file)
└── .env (optional)        # Store API Key securely (not checked into git)
________________________________________
⚙️ Installation
1.	Clone the Repository
git clone https://github.com/your-username/text-summarization-app.git
cd text-summarization-app
2.	Create Virtual Environment (Recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
3.	Install Dependencies
pip install -r requirements.txt
________________________________________
🔑 Configuration
1.	Gemini API Key
Get your API key from Google AI Studio.
2.	Store Key Securely
Create a .env file (optional but recommended):
GEMINI_API_KEY=your_api_key_here
Then load it in app.py using os.getenv("GEMINI_API_KEY").
________________________________________


🚀 Running the API
Start the FastAPI app with Uvicorn:
uvicorn app:app --reload
API will run at:
➡ http://127.0.0.1:8000
Swagger UI available at:
➡ http://127.0.0.1:8000/docs
________________________________________
📡 API Endpoint
POST /summarize-text
Request Body
{
  "text": "Machine learning is a field of AI that focuses on building systems that learn from data.",
  "max_tokens": 200
}
Field	Type	Required	Description
text	str	✅	Text you want summarized
max_tokens	int	❌	Maximum output length (default = 300)
________________________________________
Response Example
{
  "summary": "Machine learning is a branch of AI that creates systems capable of learning from data."
}
________________________________________
🧪 Testing with cURL
curl -X POST "http://127.0.0.1:8000/summarize-text" \
-H "Content-Type: application/json" \
-d '{"text": "Deep learning uses neural networks to learn patterns from data.", "max_tokens": 100}'
________________________________________

📦 Dependencies
•	FastAPI – Web framework for API
•	Uvicorn – ASGI server
•	Pydantic – Data validation
•	Requests – To call Gemini API
requirements.txt example:
fastapi
uvicorn
pydantic
requests
python-dotenv
________________________________________
🛡 Error Handling
Error Code	Cause	Example Response
400	Invalid request body	{"detail": "text field is required"}
500	Gemini API error	{"error": "Failed to generate summary"}
________________________________________
📄 Future Enhancements
•	Add multiple summarization styles (short, detailed, bullet points)
•	Add rate limiting to prevent API abuse
•	Add streaming support for large documents


