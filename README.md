\# AI/ML Internship Project – KaviyaBot



\## Project Overview



KaviyaBot is an AI-powered chatbot and machine learning application built using Python and FastAPI.



It provides:

\- AI chatbot interaction.

\- Document-based question answering using RAG.

\- Spam message prediction using Machine Learning.

\- Chat history storage using SQLite.

\- Web-based chat interface.



\## Technologies Used



\- Python

\- FastAPI

\- Google Gemini API

\- Sentence Transformers

\- Machine Learning

\- Scikit-learn

\- SQLAlchemy

\- SQLite

\- HTML, CSS and JavaScript

\- Pytest

\- Git and GitHub



\## Project Structure



```text

Day1-Python-Internship/

│

├── main.py

├── database.py

├── models.py

├── schemas.py

├── day14\_rag.py

├── day12\_spam\_classifier.py

├── spam\_model.joblib

├── tfidf\_vectorizer.joblib

├── documents/

├── static/

│   └── index.html

├── tests/

│   └── test\_main.py

├── .env.example

├── .gitignore

├── requirements.txt

└── README.md

```



\## Setup Instructions



\### 1. Clone the Repository



```bash

git clone https://github.com/Kaviya1807/Internship.git

cd Internship

```



\### 2. Create Virtual Environment



```bash

python -m venv venv

```



\### 3. Activate Virtual Environment



Windows PowerShell:



```powershell

Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass

.\\venv\\Scripts\\Activate.ps1

```



\### 4. Install Requirements



```bash

pip install -r requirements.txt

```



\### 5. Configure API Key



Create a `.env` file in the project folder.



Add your Gemini API key:



```text

GEMINI\_API\_KEY=your\_actual\_api\_key

```



Never upload your `.env` file or API key to GitHub.



\### 6. Run the Application



```bash

python -m uvicorn main:app --host 127.0.0.1 --port 8000 --reload

```



Open the application:



\- Chat UI: http://127.0.0.1:8000/chat-page

\- API Documentation: http://127.0.0.1:8000/docs

\- Health Check: http://127.0.0.1:8000/health



\## API Endpoints



| Method | Endpoint | Description |

|---|---|---|

| GET | `/health` | Check application status |

| POST | `/chat` | Chat with KaviyaBot |

| POST | `/predict` | Predict spam or non-spam |

| GET | `/history` | Retrieve chat history |

| POST | `/documents/ask` | Ask questions about documents |

| GET | `/notes/` | Retrieve notes |

| POST | `/notes/` | Create a note |



\## Machine Learning Prediction



Example request:



```json

{

&#x20; "text": "Congratulations! You won a free prize. Click now"

}

```



Example response:



```json

{

&#x20; "input": "Congratulations! You won a free prize. Click now",

&#x20; "prediction": "spam"

}

```



\## Chat History



Chat messages and responses are stored in an SQLite database.



The `/history` endpoint retrieves previous conversations, including after restarting the application.



\## RAG – Document Question Answering



KaviyaBot uses Retrieval-Augmented Generation (RAG) to retrieve relevant information from documents and generate answers.



Main steps:



1\. Load documents.

2\. Split documents into chunks.

3\. Generate embeddings.

4\. Retrieve relevant information.

5\. Generate an answer using the LLM.



\## Architecture



```mermaid

flowchart TD

&#x20;   A\[User] --> B\[Chat Web Interface]

&#x20;   B --> C\[FastAPI Application]

&#x20;   C --> D\[RAG Document Retrieval]

&#x20;   C --> E\[Gemini AI Chatbot]

&#x20;   C --> F\[ML Spam Prediction]

&#x20;   C --> G\[SQLite Database]

&#x20;   D --> E

&#x20;   E --> G

&#x20;   F --> H\[Prediction Result]

&#x20;   G --> I\[Chat History]

&#x20;   H --> B

&#x20;   I --> B

```



\## Run Tests



```bash

pytest -v

```



\## Test Results



\- 10 automated tests passed.

\- Health API tested successfully.

\- Spam prediction API tested successfully.

\- Chat history API tested successfully.

\- Database persistence verified after server restart.



\## Author



\*\*Kaviya A\*\*



Aspiring AI/ML Engineer



GitHub: https://github.com/Kaviya1807



Portfolio: https://kaviya1807.github.io/Kaviyaportfolio/



