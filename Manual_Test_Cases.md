# Manual Test Cases – UI Flow
Flow: Login → Create Lead → List Lead

| Test Case ID | Preconditions | Steps | Expected Result |
|--------------|---------------|-------|----------------|
| TC01 | User has valid credentials | Open app → Enter valid email & password → Click Login | User is logged in, dashboard displayed |
| TC02 | None | Enter invalid email/password → Click Login | Error message shown, login fails |
| TC03 | None | Leave email/password blank → Click Login | Validation error shown, login not allowed |
| TC04 | Logged in | Click “Create Lead” → Enter valid details → Save | Lead created successfully, confirmation message shown |
| TC05 | Logged in | Try to create lead with missing mandatory fields | Validation error shown, lead not created |
| TC06 | Logged in | Enter invalid email format → Save | Error message shown, lead not created |
| TC07 | Logged in | Enter very long name (>255 chars) → Save | System handles gracefully (error or truncation) |
| TC08 | Logged in | Create duplicate lead (same email) → Save | System prevents duplicates or shows error |
| TC09 | Logged in | Navigate to dashboard → View leads list | Leads list displayed with pagination |
| TC10 | Logged in | Create multiple leads → Navigate to list | All created leads appear in list |
| TC11 | Logged in | Refresh dashboard after creating lead | Newly created lead persists and is visible |
| TC12 | Logged in | Try to save without filling any field | Validation errors shown |
