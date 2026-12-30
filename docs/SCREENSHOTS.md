# EventSphere – Screenshots and Evidence

## 1. Introduction

This document provides an index of screenshots and supporting evidence collected during the development and testing of EventSphere.

Screenshots should be captured from the actual development environment. They should demonstrate application implementation, API functionality, automated testing and security analysis.

## 2. Project Setup Evidence

| Screenshot ID | Screenshot Description | Suggested Filename |
|---|---|---|
| SS-01 | EventSphere project structure in VS Code | 01_project_structure.png |
| SS-02 | Django development server running | 02_django_server.png |
| SS-03 | Django admin panel with user roles | 03_admin_panel.png |

## 3. API Implementation Evidence

| Screenshot ID | Screenshot Description | Suggested Filename |
|---|---|---|
| SS-04 | User registration API in Postman | 04_user_registration.png |
| SS-05 | Successful login and authenticated profile | 05_authentication.png |
| SS-06 | Published events API response | 06_event_list.png |
| SS-07 | Student registration for an event | 07_event_registration.png |
| SS-08 | Attendance marking API | 08_attendance_marking.png |
| SS-09 | Certificate issuance API | 09_certificate_issuance.png |
| SS-10 | Generated PDF certificate | 10_generated_certificate.png |
| SS-11 | Public certificate verification response | 11_certificate_verification.png |

## 4. Testing Evidence

| Screenshot ID | Screenshot Description | Suggested Filename |
|---|---|---|
| SS-12 | Complete Django automated test execution | 12_all_tests_passed.png |
| SS-13 | Authentication test results | 13_auth_tests.png |
| SS-14 | Registration test results | 14_registration_tests.png |
| SS-15 | Attendance and certificate test results | 15_attendance_certificate_tests.png |

## 5. Security Evidence

| Screenshot ID | Screenshot Description | Suggested Filename |
|---|---|---|
| SS-16 | Bandit production-code scan | 16_bandit_production_scan.png |
| SS-17 | Bandit full-project scan | 17_bandit_full_scan.png |
| SS-18 | pip-audit vulnerability report | 18_pip_audit.png |
| SS-19 | Git ignore verification for .env | 19_env_gitignore.png |

## 6. GitHub Evidence

| Screenshot ID | Screenshot Description | Suggested Filename |
|---|---|---|
| SS-20 | EventSphere GitHub repository homepage | 20_github_repository.png |
| SS-21 | Project documentation folder | 21_github_documentation.png |
| SS-22 | Git commit history | 22_git_commit_history.png |

## 7. Evidence Collection Guidelines

1. Capture screenshots directly from the actual application or terminal.
2. Ensure important commands and results are readable.
3. Do not modify test results or security scan output.
4. Do not expose passwords, secret keys, session cookies or access tokens.
5. Use the suggested filenames for consistent organization.
6. Store the screenshots in a folder named `docs/screenshots/`.
7. Only mark evidence as collected after the corresponding screenshot has actually been captured.

## 8. Repository

GitHub Repository: https://github.com/arlad29/EventSphere

**Note:** The filenames above are suggested evidence filenames. They do not represent screenshots already collected.