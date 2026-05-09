# Digital Diary Management System

## Introduction
In today’s fast-paced digital world, students, employees, professionals, and individuals often struggle to organize their daily thoughts, schedules, personal notes, reminders, and important memories in a secure and accessible manner. Traditional paper diaries can be easily lost, damaged, or accessed by unauthorized people. Existing note-taking applications may not provide proper privacy, personalized diary management, reminder tracking, and secure authentication in a single platform.

The **Digital Diary Management System** is a real-time web-based application developed using **Python, Django, SQLite, HTML, CSS, and JavaScript** that allows users to securely maintain their personal daily diary entries online. The system provides features such as user authentication, secure diary storage, reminder notifications, daily note management, and personal activity tracking. The application ensures privacy, accessibility, and ease of use while simulating a real-life digital diary platform.

---

## Purpose of the Work
The main objective of this project is to design and develop a secure, dynamic, and user-friendly digital diary platform. By migrating from a physical notebook to a digital environment, the system effectively solves common issues like data loss, lack of privacy, and difficulty in organizing or searching past entries.

The system empowers users to:
* **Maintain Privacy:** Securely store personal memories and daily thoughts behind a robust authentication system.
* **Stay Organized:** Easily search, filter, and categorize daily notes without manually flipping through pages.
* **Boost Productivity:** Keep track of important deadlines, exam dates, or personal goals using the integrated reminder and notification system.
* **Ensure Accessibility:** Access personal records anytime and anywhere from a responsive web application.

---

## Functions and Features

### 1. User Authentication Module
- **User Registration:** Secure account creation with password validation.
- **Login/Logout:** Session-based authentication to ensure data privacy.
- **Access Control:** All diary data is restricted and visible only to the respective logged-in user.

### 2. Diary Entry Management Module
- **Create Entries:** Write daily notes with titles, rich content, category, and mood tracking.
- **Edit/Delete:** Update previous memories or remove unwanted records.
- **View Records:** A clean, date-wise organized view of all personal entries.

### 3. Reminder Management Module
- **Set Reminders:** Schedule tasks with specific dates and times.
- **Validation:** Automatic validation prevents users from setting reminders in the past.
- **Upcoming Tasks Dashboard:** Keep track of pending schedules and upcoming events on the main dashboard.

### 4. Search and Filter Module
- **Keyword Search:** Instantly find past entries by searching for specific words in titles or content.
- **Category Filter:** Filter notes based on user-defined categories (e.g., Work, Personal, Study).

### 5. Premium UI/UX Design
- **Glassmorphism Aesthetic:** A modern, frosted-glass design system with smooth micro-animations.
- **Dark/Light Theme Switcher:** User-selectable themes stored locally for a personalized viewing experience.
- **Responsive Layout:** Adjusts seamlessly across different screen sizes.

---

## System Workflow Diagram

```mermaid
flowchart TD
    Start([User Opens App]) --> CheckAuth{Is Logged In?}
    
    %% Authentication Flow
    CheckAuth -- No --> AuthChoices[Login / Register]
    AuthChoices --> |Register| RegForm[Enter Details]
    RegForm --> ValidateReg{Valid?}
    ValidateReg -- No --> RegForm
    ValidateReg -- Yes --> SaveUser[(Save to DB)]
    SaveUser --> AuthChoices
    AuthChoices --> |Login| LogForm[Enter Credentials]
    LogForm --> ValidateLog{Valid?}
    ValidateLog -- No --> LogForm
    ValidateLog -- Yes --> CreateSession[Create Session]
    CreateSession --> Dashboard
    
    %% Main Dashboard Flow
    CheckAuth -- Yes --> Dashboard((Dashboard))
    
    Dashboard --> ActionCreateEntry[Create Diary Entry]
    Dashboard --> ActionViewEntries[View All Entries]
    Dashboard --> ActionReminder[Set Reminder]
    Dashboard --> ActionLogout[Logout]
    
    %% Diary Flow
    ActionCreateEntry --> EntryForm[Fill Title, Content, Mood]
    EntryForm --> SaveEntry[(Store in DB)]
    SaveEntry --> Dashboard
    
    ActionViewEntries --> EntryList[Search & Filter Entries]
    EntryList --> SelectEntry[Select Specific Entry]
    SelectEntry --> EditEntry[Edit Entry]
    SelectEntry --> DeleteEntry[Delete Entry]
    EditEntry --> SaveEntry
    DeleteEntry --> RemoveEntry[(Remove from DB)]
    RemoveEntry --> Dashboard
    
    %% Reminder Flow
    ActionReminder --> RemForm[Set Task & Future Date]
    RemForm --> ValidateTime{Is Future?}
    ValidateTime -- No --> RemForm
    ValidateTime -- Yes --> SaveRem[(Store in DB)]
    SaveRem --> Dashboard
    
    %% Logout Flow
    ActionLogout --> DestroySession[Destroy Session]
    DestroySession --> Start
```

---

## Tech Stack
* **Backend:** Python, Django
* **Database:** SQLite
* **Frontend:** HTML5, CSS3 (Vanilla CSS with Custom Variables), JavaScript (DOM Manipulation)
* **Styling Framework:** Custom Glassmorphism UI
