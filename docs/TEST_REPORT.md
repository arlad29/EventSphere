# EventSphere - Automated Test Report

## 1. Introduction

This document presents the automated testing results of EventSphere, a College Event and Participation Management System developed using Django and Django REST Framework.

The objective of testing was to verify the functionality, business rules, authentication and authorization mechanisms of the implemented services.

## 2. Testing Environment

| Component | Details |
|---|---|
| Programming Language | Python 3.14.8 |
| Backend Framework | Django 6.1.4 |
| REST API Framework | Django REST Framework 3.18.3 |
| Database | SQLite |
| Testing Framework | Django TestCase |
| API Testing | DRF APIClient |
| Total Automated Tests | 22 |

## 3. Test Case Summary

| Sr. No. | Module | Number of Test Cases | Passed |
|---:|---|---:|---:|
| 1 | Authentication and Authorization | 5 | 5 |
| 2 | Event Management | 1 | 1 |
| 3 | Registration Management | 6 | 6 |
| 4 | Attendance Management | 3 | 3 |
| 5 | Certificate Management | 7 | 7 |
| | **Total** | **22** | **22** |

## 4. Detailed Test Cases

### 4.1 Authentication and Authorization

| Test ID | Test Scenario | Expected Result |
|---|---|---|
| AUTH-01 | Register a new student | Student account is created successfully |
| AUTH-02 | Login using valid credentials | Login succeeds |
| AUTH-03 | Login using invalid credentials | Login is rejected |
| AUTH-04 | Access profile without authentication | Access is denied |
| AUTH-05 | Access profile with authentication | User profile is returned |

### 4.2 Event Management

| Test ID | Test Scenario | Expected Result |
|---|---|---|
| EVT-01 | Student attempts to create an event | Request is rejected with HTTP 403 |

### 4.3 Registration Management

| Test ID | Test Scenario | Expected Result |
|---|---|---|
| REG-01 | Student registers for a published event | Registration succeeds |
| REG-02 | Student attempts duplicate registration | Duplicate registration is rejected |
| REG-03 | Student registers for a draft event | Registration is rejected |
| REG-04 | Student registers after the deadline | Registration is rejected |
| REG-05 | Student registers when event capacity is full | Registration is rejected |
| REG-06 | Student views registrations | Only the student's own registrations are returned |

### 4.4 Attendance Management

| Test ID | Test Scenario | Expected Result |
|---|---|---|
| ATT-01 | Student attempts to mark attendance | Access is denied |
| ATT-02 | Administrator marks attendance | Attendance is recorded successfully |
| ATT-03 | Attempt to create duplicate attendance | Duplicate attendance is rejected |

### 4.5 Certificate Management

| Test ID | Test Scenario | Expected Result |
|---|---|---|
| CERT-01 | Organizer issues a certificate to a student marked present | Certificate is issued |
| CERT-02 | Issue certificate without attendance | Request is rejected |
| CERT-03 | Issue certificate to a student marked absent | Request is rejected |
| CERT-04 | Issue a duplicate certificate | Duplicate issuance is rejected |
| CERT-05 | Verify a valid certificate | Certificate details are returned |
| CERT-06 | Verify an invalid certificate UUID | HTTP 404 is returned |
| CERT-07 | Organizer attempts to issue a certificate for another organizer's event | Access is denied with HTTP 403 |

## 5. Test Execution

The complete test suite was executed from the project root using:

```powershell
python manage.py test
```

### Execution Result

| Metric | Result |
|---|---:|
| Tests discovered | 22 |
| Tests passed | 22 |
| Tests failed | 0 |
| Tests with errors | 0 |
| Overall status | PASS |

## 6. Conclusion

All 22 automated test cases passed successfully.

The testing process verified the main application services, including authentication, event management, registration, attendance and certificate issuance.

The results demonstrate that the implemented functionality and tested access-control rules behave as expected under the tested conditions.


