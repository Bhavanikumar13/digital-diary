# Testing Plan: Digital Diary Management System

## 1. Introduction
This document outlines the comprehensive testing strategy and manual test cases for the Digital Diary Management System. The goal is to ensure all modules function correctly under various conditions, edge cases are properly handled, and user data remains private and secure.

## 2. Testing Strategy
* **Functional Testing:** Verify that all core features (Auth, CRUD operations, Search/Filter) work according to the requirements.
* **UI/UX Testing:** Ensure the interface is responsive, error messages display correctly, and the theme switcher works.
* **Security Testing:** Ensure users cannot access other users' diaries or bypass authentication.
* **Edge Case Testing:** Test boundary values, such as empty inputs or past dates for reminders.

---

## 3. Manual Test Cases

### 3.1 Authentication & Authorization
| Test ID | Scenario | Steps to Execute | Expected Result | Pass/Fail |
|---------|----------|------------------|-----------------|-----------|
| TC-AUTH-01 | Successful Registration | 1. Go to Sign Up<br>2. Enter valid unique username, email, and matching passwords.<br>3. Submit. | Redirected to Login with a success message. User saved in DB. | |
| TC-AUTH-02 | Password Mismatch | 1. Go to Sign Up<br>2. Enter mismatched passwords.<br>3. Submit. | Form rejects submission. Error message "password and confirm_password does not match" displayed. | |
| TC-AUTH-03 | Duplicate Username | 1. Go to Sign Up<br>2. Enter an already existing username.<br>3. Submit. | Form rejects submission. Django user validation error displayed. | |
| TC-AUTH-04 | Successful Login | 1. Go to Login<br>2. Enter valid credentials.<br>3. Submit. | Redirected to Dashboard. Success message displayed. | |
| TC-AUTH-05 | Invalid Login Credentials | 1. Go to Login<br>2. Enter wrong username/password.<br>3. Submit. | Form rejects submission. "Invalid username or password" displayed. | |
| TC-AUTH-06 | Unauthorized Access | 1. Log out.<br>2. Manually enter URL `/entry/new/` in the browser. | Redirected to `/login/?next=/entry/new/`. Cannot access the page. | |

### 3.2 Diary Entry Management
| Test ID | Scenario | Steps to Execute | Expected Result | Pass/Fail |
|---------|----------|------------------|-----------------|-----------|
| TC-DIARY-01 | Create New Entry | 1. Log in.<br>2. Click "New Entry"<br>3. Fill Title and Content.<br>4. Submit. | Redirected to Dashboard. New entry appears under "Recent Entries". | |
| TC-DIARY-02 | Create Empty Entry | 1. Go to "New Entry"<br>2. Leave Title or Content empty.<br>3. Submit. | HTML5 and Django validation prevent submission. Field error shown. | |
| TC-DIARY-03 | Edit Entry | 1. Click "Edit" on an existing entry.<br>2. Change the title/content.<br>3. Submit. | Redirected to Dashboard. Updated data reflects immediately. | |
| TC-DIARY-04 | Delete Entry | 1. Click "Delete" on an entry.<br>2. Confirm deletion. | Redirected to Dashboard. Entry is permanently removed from DB. | |

### 3.3 Reminder Management
| Test ID | Scenario | Steps to Execute | Expected Result | Pass/Fail |
|---------|----------|------------------|-----------------|-----------|
| TC-REM-01 | Set Future Reminder | 1. Click "Set Reminder".<br>2. Enter Task and select a future date/time.<br>3. Submit. | Redirected to Dashboard. Reminder appears under "Upcoming Reminders". | |
| TC-REM-02 | Set Past Reminder | 1. Click "Set Reminder".<br>2. Select a date/time that has already passed.<br>3. Submit. | Form rejects submission. Custom error "Reminder date cannot be in the past" displayed below input. | |
| TC-REM-03 | Edit Reminder Time | 1. Click "Edit" on a reminder.<br>2. Change to a new future date.<br>3. Submit. | Updates successfully and reflects on Dashboard. | |

### 3.4 Search and Filter
| Test ID | Scenario | Steps to Execute | Expected Result | Pass/Fail |
|---------|----------|------------------|-----------------|-----------|
| TC-SRCH-01 | Keyword Search (Match) | 1. Go to "All Entries".<br>2. Enter a word existing in an entry's title/content.<br>3. Click Search. | Only entries containing the keyword are displayed. | |
| TC-SRCH-02 | Keyword Search (No Match)| 1. Enter a random/non-existent word.<br>2. Click Search. | Shows "No entries found" empty state graphic. | |
| TC-SRCH-03 | Filter by Category | 1. Enter exactly "Work" in Category filter.<br>2. Click Search. | Only entries with the category "Work" are shown. | |

### 3.5 Security & Data Privacy
| Test ID | Scenario | Steps to Execute | Expected Result | Pass/Fail |
|---------|----------|------------------|-----------------|-----------|
| TC-SEC-01 | Data Isolation | 1. Create entry on User A.<br>2. Log out, log in as User B.<br>3. Check Dashboard/All Entries. | User B cannot see User A's entries. | |
| TC-SEC-02 | URL Tampering (Edit) | 1. Log in as User B.<br>2. Attempt to visit `/entry/<User_A_Entry_ID>/edit/`. | Server returns a 404 Error (Object not found for this user). | |

### 3.6 User Interface & Responsiveness
| Test ID | Scenario | Steps to Execute | Expected Result | Pass/Fail |
|---------|----------|------------------|-----------------|-----------|
| TC-UI-01 | Dark/Light Mode Toggle | 1. Click the Sun/Moon icon in Navbar. | Theme switches instantly. Colors adjust seamlessly. | |
| TC-UI-02 | Local Storage Persistence| 1. Switch to Light Mode.<br>2. Refresh the page. | Page remains in Light Mode. | |
| TC-UI-03 | Mobile Responsiveness | 1. Resize browser window to mobile width. | CSS Grid collapses to a single column gracefully. | |

---

## 4. Execution Protocol
To execute this testing plan locally:
1. Ensure the development server is running (`python manage.py runserver`).
2. Follow the "Steps to Execute" for each Scenario.
3. Compare the behavior against the "Expected Result".
4. Mark Pass/Fail in the final column.
