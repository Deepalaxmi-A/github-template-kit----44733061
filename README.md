# github-template-kit----44733061
# My AI Portfolio

**Name:** Deepalaxmi A  
**Course:** T.I.M.E. Generative AI Module  
**Batch / Year:** 2024–2028 Batch | 3rd Year

## About me

I am Deepalaxmi A, a third-year B.E. CSE with Data Science student at Sathyabama Institute of Science and Technology.

I am interested in Python, Data Science, Artificial Intelligence and Generative AI. Through this course, I learned to use AI tools and build practical applications.

## Skills I learned

- Python Programming
- Generative AI and Large Language Models (LLMs)
- Prompt Engineering
- Streamlit Application Development
- Data Analysis using Pandas
- Data Visualization
- Groq API Integration
- AI-assisted Application Development

## My work

| Day | Folder | What is inside |
|-----|--------|----------------|
| 1 | [day1](day1/) | Hallucination log, tool comparison |
| 2 | [1-prompt-templates](1-prompt-templates/) | 5 best prompts, before and after, score sheet |
| 3-4 | [2-ai-coding](2-ai-coding/) | Code written with AI, a bug I found and fixed |
| 4 | [3-productivity](3-productivity/) | Summary, email, slide outline |
| 5 | [4-mini-project](4-mini-project/) | Event Registration Insight & Mailer project |
| 5 | [5-reflection.md](5-reflection.md) | What AI did well, where it failed |

---

## Mini Project: Event Registration Insight & Mailer

### Project Description

Event Registration Insight & Mailer is a Python-based web application developed using Streamlit and Generative AI.

The application helps analyse event registration details, calculate attendance statistics and generate AI-based email drafts and HOD reports.

### Objectives

- Analyse event registration data.
- Calculate attendance percentages.
- Compare attendance across events and departments.
- Generate thank-you emails for participants.
- Generate missed-you emails for absent participants.
- Create invitation emails for new events.
- Generate reports for the Head of Department (HOD).

### Technologies Used

- Python
- Streamlit
- Pandas
- Groq API
- Llama 3.3 70B Versatile
- Python-dotenv
- CSV

### Features

1. **CSV Upload:** Upload event registration data.
2. **Data Validation:** Check whether the uploaded file contains all required columns.
3. **Data Cleaning:** Clean and process registration data using Pandas.
4. **Attendance Dashboard:** Display attendance statistics using tables and bar charts.
5. **Email Generation:** Generate thank-you, missed-you and invitation emails using AI.
6. **HOD Report:** Generate event attendance reports using calculated statistics.
7. **Placeholder Handling:** Automatically fill participant, event and department details in email drafts.

### Project Files

| File Name | Description |
|-----------|-------------|
| app.py | Main Streamlit application |
| logic.py | Data validation, cleaning and calculations |
| llm.py | Groq API and AI response integration |
| generate_data.py | Generates sample event registration data |

### How to Run the Project

**Step 1: Install the required libraries**

```bash
pip install streamlit pandas groq python-dotenv
```

**Step 2: Add your Groq API key**

Create a `.env` file and add:

```text
GROQ_API_KEY=your_groq_api_key
```

**Step 3: Generate sample data**

```bash
python generate_data.py
```

Make sure the `data` folder exists before running this command.

**Step 4: Run the application**

```bash
streamlit run app.py
```

**Step 5: Upload the CSV file**

Upload `event_registrations.csv` through the Streamlit application to view the dashboard and generate reports.

### Expected CSV Columns

- reg_id
- event_name
- department
- year_of_study
- registered_on
- attended
- feedback_score

### Future Enhancements

- Export attendance reports as PDF or Excel.
- Add more interactive dashboard features.
- Enable automatic email sending.
- Add more event analytics and visualizations.

---

## Learning Outcome

Through this mini project, I learned how to integrate Generative AI with Python applications, analyse data using Pandas, build interactive dashboards using Streamlit and generate AI-based content using the Groq API.

This project helped me understand the practical applications of Generative AI in event management and data analysis.
