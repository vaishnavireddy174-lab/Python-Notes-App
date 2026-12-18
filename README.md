# 📝 Quick Notes App

## 📌 Project Description
Quick Notes is a simple full-stack web application developed using Python, Flask, SQLite, HTML, CSS, and JavaScript.

It allows users to create and save notes easily. Notes are stored permanently in an SQLite database and displayed instantly without reloading the page.

## ✨ Features
- Add and save notes.
- Display saved notes.
- Show newest notes first.
- Prevent empty notes from being saved.
- Store notes in an SQLite database.
- Preserve notes after restarting the server.
- Update the page using JavaScript Fetch API without reloading.

## 🛠️ Technologies Used
- Python
- Flask
- SQLite
- HTML
- CSS
- JavaScript
- Fetch API

## 📂 Project Structure

```text
Python-Notes-App/
│
├── static/
│   ├── app.js
│   ├── index.html
│   └── style.css
│
├── app.py
├── notes.db
├── check_notes.py
├── cleanup.py
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

1. Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Open the project folder:

```bash
cd Python-Notes-App
```

3. Install dependencies:

```bash
python -m pip install -r requirements.txt
```

4. Start the Flask application:

```bash
python app.py
```

5. Open your browser:

```text
http://127.0.0.1:5000
```

## 🔗 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /notes | Retrieve all notes |
| POST | /notes | Save a new note |

### POST Request Example

```json
{
  "text": "My first note"
}
```

- `201` – Note saved successfully.
- `400` – Empty note rejected.

## 🧪 Testing

Automated testing was completed using:

```bash
python check_notes.py
```

Restart persistence test:

```bash
python check_notes.py --after-restart
```

### Test Results
- All 6 initial automated checks passed.
- All 3 restart checks passed.
- Empty note validation passed.
- Database persistence verified.

## 📸 Application Screenshot

Add your application screenshot inside a folder named `screenshots`, then display it here:

```markdown
![Quick Notes App](screenshot.png)
```

## 🎯 Learning Outcomes

- Learned Python Flask backend development.
- Understood SQLite database operations.
- Practiced REST API development.
- Used JavaScript Fetch API.
- Learned frontend and backend integration.

---

**Developed as a Full Stack Development Project.**
