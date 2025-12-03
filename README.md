# Patient No Show Prediction System-ASSIGNMENT 6

A Python program that analyzes appointment patterns to predict patient no-shows,
so staff can send proactive reminders and reduce wasted provider time.

---

## 1. Project Overview

Hospitals lose time and money when patients miss appointments without canceling.
This program uses past appointment data (day, time, weather, and patient
history) to:

- Calculate overall no-show statistics  
- Highlight patterns by day of week, time of day, and weather  
- Flag upcoming appointments that are **high-risk** for no-shows  
- Generate a plain-text report with findings and recommendations

The output is written to the console and can be copied directly into emails,
documents, or slide decks for hospital leadership.

---

## 2. Installation & Requirements

1. **Python version**

   - Python **3.8 or higher** 

2. **Libraries**

   - Only the **Python standard library** is used  
     (`collections` and `typing`).  

3. **Files**

   - `boye_samuel_week6_assignmnet` – main program  
   - `README.md` – this documentation  

Place both files in the same directory.

---

## 3. Usage

From a terminal or command prompt, navigate into the project folder and run:

```bash
python boye_samuel_week6_assignmnet.py
