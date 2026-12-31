
# 💰 SpendWise – Smart Expense Tracker

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-Framework-red)
![SQLite](https://img.shields.io/badge/Database-SQLite-green)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analytics-purple)
![Status](https://img.shields.io/badge/Status-Working-brightgreen)

## 📌 About the Project

SpendWise is a Python-based personal expense tracker and financial analytics dashboard designed to help users manage daily expenses, monitor budgets and understand their spending patterns.

I wanted to explore how Python and data analytics could be combined to build an interactive application that solves a practical, everyday problem.

This project helped me gain hands-on experience with Streamlit, database integration, data visualization, dependency management and application debugging.

## ✨ Features

- Add, edit and delete expenses.
- Organize expenses into different categories.
- Monitor monthly budgets and remaining balances.
- Visualize spending patterns through interactive charts.
- Filter expenses by date and category.
- Export expense reports in CSV format.
- Store transaction records using SQLite.
- Interactive and user-friendly dashboard.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Streamlit | Interactive web application |
| SQLite | Database management |
| Pandas | Data processing and analysis |
| Plotly | Interactive data visualization |
| VS Code | Development environment |
| GitHub | Version control and project hosting |

## 📂 Project Structure

```text
SpendWise/
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## 🚀 Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/richa200313/spendwise-python-expense-tracker.git
```

### 2. Navigate to the project directory

```bash
cd spendwise-python-expense-tracker
```

### 3. Create a virtual environment

Python 3.11 is recommended because it is the version on which I successfully ran this application.

```bash
py -3.11 -m venv spendwise_env
```

### 4. Activate the virtual environment

For Windows Command Prompt:

```cmd
spendwise_env\Scripts\activate
```

### 5. Install the required libraries

```bash
python -m pip install -r requirements.txt
```

### 6. Run the application

```bash
python -m streamlit run app.py
```

Open http://localhost:8501 in your browser.

## 🧩 Challenges I Faced and How I Solved Them

Running this project was not as straightforward as I initially expected. I encountered several technical issues, which turned into valuable learning experiences.

### 1. Streamlit Connection Errors

When I first launched the application, the dashboard appeared briefly, but the browser repeatedly displayed a connection error.

Initially, I thought it was a browser-related issue. I tried refreshing the page, restarting Streamlit and changing localhost ports. Unfortunately, the problem continued.

### 2. JavaScript Module Loading Errors

I encountered the following error:

```text
TypeError: Failed to fetch dynamically imported module
```

Several dashboard components failed to load properly.

To understand whether the issue was with Streamlit or my application, I ran the official Streamlit demo.

```bash
python -m streamlit hello
```

The demo worked successfully, which helped me narrow down the problem.

### 3. Unexpected Server Termination

Another frustrating issue was that the Streamlit server started successfully but suddenly terminated without displaying a normal Python exception.

I used Python's fault handler and Streamlit's debug logging to investigate the issue.

```bash
python -X faulthandler -m streamlit run app.py --logger.level debug
```

This revealed a crash stack trace and helped me understand that the browser connection error was a consequence of the server stopping.

### 4. Python Version Compatibility

I was initially using Python 3.15. After checking the installed Python versions on my system, I discovered that Python 3.11 was also available.

```bash
py -0p
```

Instead of uninstalling Python 3.15, I created a separate virtual environment using Python 3.11.

I installed the required dependencies again and restarted the application.

Finally, SpendWise worked successfully!

Although I could not identify the exact library responsible for the crash, switching to Python 3.11 in an isolated environment resolved the issue.

### 5. Understanding Virtual Environments

This experience helped me understand the importance of virtual environments for:

- Managing project-specific dependencies.
- Avoiding library conflicts.
- Working with different Python versions.
- Creating reproducible development environments.

## 📚 What I Learned

- Building and running interactive Python applications.
- Integrating Python with SQLite.
- Exploring data analytics and visualization.
- Managing Python packages and dependencies.
- Creating and activating virtual environments.
- Troubleshooting server and browser connection errors.
- Using terminal commands and debugging tools.
- Preparing applications for GitHub and deployment.

One of my biggest takeaways from this project is that software development is not just about writing code. It is also about understanding problems, experimenting with different solutions and learning from errors.

## 🔮 Future Improvements

- User authentication and individual accounts.
- Automatic expense categorization using machine learning.
- AI-powered spending recommendations.
- Monthly and yearly financial reports.
- PDF report generation.
- Recurring expense reminders.
- Improved mobile responsiveness.
- Cloud database integration.
- Public application deployment.

## ⚠️ Current Limitations

SpendWise is currently a demonstration project using a local SQLite database. It does not provide individual user authentication.

A public deployment may share stored data between visitors and may not retain records permanently. Users should avoid entering confidential financial information.

## 🤖 AI-Assisted Development

This project was created with AI assistance for initial code generation, documentation and troubleshooting.

I personally worked through the application setup, investigated runtime errors, configured the Python environment and successfully launched the application.

## 👩‍💻 About the Developer

**Reecha**

Python | Web Development | Data Analytics | AI Enthusiast

I have professional experience in web development and as a Junior Data Analyst at PhiXgen Pvt. Ltd.

I enjoy exploring emerging technologies, solving practical problems and continuously improving my technical skills. My current interests include Artificial Intelligence, Cybersecurity, Agentic AI and open-source development.

Outside technology, I love discovering interesting facts about anything and everything, and I am currently learning German. 🇩🇪

- GitHub: [richa200313](https://github.com/richa200313)
- LinkedIn: [Reecha](https://www.linkedin.com/in/reecha-3a4931249/)

## 🤝 Contributions

Feedback, suggestions and contributions are always welcome.

If you find this project interesting, feel free to give it a ⭐.

---

**Stay curious. Keep learning. Build something meaningful.**
