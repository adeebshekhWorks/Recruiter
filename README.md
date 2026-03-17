# LinkedIn People Search Automation (n8n + Apify + Streamlit)

This project automates **LinkedIn people discovery** based on specific **tags/keywords and locations**.

Using **n8n workflows**, the **Apify LinkedIn scraper API**, and a **Streamlit UI**, the system searches for relevant professionals and categorizes them based on whether they are **"Open to Work"** or **Neutral**.

The results are automatically stored in **Google Sheets** with separate sheets for each category.

---

# Project Overview

This automation helps streamline the process of finding professionals for:

- Hiring
- Networking
- Lead generation
- Market research

Instead of manually searching LinkedIn, this system allows users to simply enter:

- **Search Tags** (Example: Data Scientist, ML Engineer)
- **Number of Candidates Required**

The backend workflow then automatically searches LinkedIn and stores the results.

---

# System Architecture

The system consists of three main components:

### 1. Streamlit UI
A simple interface where users can input:

- Tags / Keywords
- Number of candidates required

The UI sends these parameters to the **n8n webhook**.

---

### 2. n8n Workflow Automation

The n8n workflow performs the following steps:

1. **Webhook Trigger**
   - Receives tags and candidate count from Streamlit UI.

2. **Edit Fields**
   - Formats the input parameters.

3. **Apify Actor Execution**
   - Runs LinkedIn people search.

4. **Fetch Actor Results**
   - Retrieves scraped profile data.

5. **Aggregate Results**
   - Collects profile data into structured items.

6. **Filter Profiles**
   - Checks whether the candidate has **Open to Work enabled**.

7. **Conditional Routing**
   - Uses an **IF node** to separate candidates.

8. **Google Sheets Storage**
   - Stores the results in two different sheets.

---

### 3. Data Storage (Google Sheets)

The extracted profiles are stored in two sheets:

#### Open To Work Sheet

Profiles that have **Open to Work enabled**.

| basic_info | experience | education | profileUrl |
|-----|-----|-----|-----|

---

#### Neutral Sheet

Profiles that **do not have Open to Work enabled**.

| basic_info | experience | education | profileUrl |
|-----|-----|-----|-----|

---

# Workflow Diagram

<img width="1068" height="179" alt="image" src="https://github.com/user-attachments/assets/88918758-1988-42be-8b0a-414f4c0c180b" />

# Streamlit UI

<img width="1265" height="583" alt="image" src="https://github.com/user-attachments/assets/7396ecec-f027-4a62-af7c-bfcba3b92049" />


