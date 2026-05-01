# 🔁 Constitutional AI Critic-Revision Loop

This project implements a **Constitutional AI loop** where:

1. An AI generates a response
2. A critic evaluates it against principles
3. The response is revised
4. Process repeats for better quality

---

## 🚀 Features

* 🤖 AI response generation
* 🔍 Critique based on principles
* ✏️ Automatic revision
* 🔁 Multi-round improvement loop
* 🧠 Improves safety + quality

---

## 📁 Project Structure

```bash id="c9k2xq"
constitutional-ai-loop/
│── src/
│   ├── generator.py
│   ├── critic.py
│   ├── reviser.py
│   └── loop.py
│
│── requirements.txt
│── main.py
│── README.md
```

---

## ⚙️ Installation

### 1. Clone Repo

```bash id="pl2m8s"
git clone https://github.com/your-username/constitutional-ai-loop.git
cd constitutional-ai-loop
```

### 2. Install Dependencies

```bash id="q1zw9v"
pip install -r requirements.txt
```

---

## 🔑 Setup API Key

### Windows

```bash id="d0g7lp"
setx OPENAI_API_KEY "your_api_key"
```

### Mac/Linux

```bash id="q4h2rk"
export OPENAI_API_KEY=your_api_key
```

Restart terminal after setting.

---

## ▶️ Run Project

```bash id="b8p0ty"
python main.py
```

---

## 🔄 How It Works

1. Input prompt
2. Generate response
3. Critique using principles:

   * Be helpful
   * Avoid harmful info
   * Be honest
4. Revise response
5. Repeat loop

---

## 📊 Example

### Input

```id="5opv8d"
"How to save money on groceries?"
```

### Output

```id="h2p9rk"
Round 1 → Basic answer  
Round 2 → Improved with tips  
Final → Clear, safe, optimized response  
```

---

## 🛒 Real Use Case (RashanSetu App)

* Improve AI answers before showing users
* Better grocery suggestions
* Safer + more accurate recommendations

---

## 📌 Future Improvements

* Store results in SQL database
* Add evaluation scoring model
* Build API using FastAPI
* Add UI dashboard

---

## 🤝 Contributing

Pull requests are welcome!

---

## 📄 License

MIT License

---

## 👩‍💻 Author

Summy Kumari
GitHub: https://github.com/summykumari567
