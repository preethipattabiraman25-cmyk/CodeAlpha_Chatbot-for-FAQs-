# College FAQ Chatbot

## Project Overview

The **College FAQ Chatbot** is a Python-based chatbot developed using Flask. It helps users get answers to frequently asked college-related questions through a simple web interface.

The project uses natural language processing libraries and Python-based text processing to handle FAQ queries.

## Technologies Used

- Python
- Flask
- NLTK
- Scikit-learn
- NumPy
- HTML
- CSS

## Project Structure

```text
College_FAQ_Chatbot/
│
├── data/
│   └── faqs/
│       └── faqs.json
│
├── static/
├── templates/
│
├── app.py
├── chatbot.py
├── preprocessing.py
├── similarity.py
├── vectorization.py
├── requirements.txt
├── Readme.md
└── .gitignore
```

## Project Files

| File / Folder | Purpose |
|---|---|
| `app.py` | Flask application entry point |
| `chatbot.py` | Chatbot functionality |
| `preprocessing.py` | Text preprocessing |
| `similarity.py` | Similarity-related processing |
| `vectorization.py` | Text vectorization |
| `data/faqs/faqs.json` | Stores frequently asked questions |
| `templates/` | HTML templates |
| `static/` | Static resources such as CSS |
| `requirements.txt` | Python dependencies |

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the Project Folder

```bash
cd College_FAQ_Chatbot
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
python app.py
```

### 7. Open in Browser

Open the local address displayed in your terminal. For the default Flask development server, this is commonly:

```text
http://127.0.0.1:5000/
```

## Dependencies

The project uses the following Python libraries:

- Flask
- NLTK
- Scikit-learn
- NumPy

## How It Works

1. The user enters a college-related question.
2. The application receives the question through the Flask interface.
3. The chatbot processes the input.
4. The FAQ data is used to identify a suitable answer.
5. The response is displayed to the user.

## Future Improvements

- Add more college-related FAQs.
- Improve the chatbot's ability to understand different question formats.
- Support multiple languages.
- Improve the user interface.
- Add more advanced chatbot capabilities.


## Project Type

AI Internship Project – FAQ Chatbot

## Internship

**Program:** Artificial Intelligence Internship  
**Organization:** CodeAlpha  
**Project:** FAQ Chatbot

## Author

Preethi P

## Acknowledgement

I sincerely thank CodeAlpha for providing this opportunity to develop practical skills and gain hands-on experience in Artificial Intelligence.

---

