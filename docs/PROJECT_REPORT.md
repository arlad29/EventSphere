# EventSphere
## College Event and Participation Management System

**M.Tech Assignment Report**

### 1. Introduction

EventSphere is a web-based College Event and Participation Management System developed using Python and Django REST Framework.

The system provides a centralized platform for managing college events, student registrations, attendance records and participation certificates. It also implements authentication and role-based authorization to ensure that users can access only the operations permitted by their roles.

The project implements four priority services:

1. Event Management Service
2. Event Registration Service
3. Attendance Management Service
4. Certificate Management Service

An Authentication and Authorization Service provides user identity management and access control across the application.

### 2. Objectives

The main objectives of EventSphere are:

- To develop a centralized platform for college event management.
- To allow students to browse published events and register.
- To enable organizers to manage event attendance.
- To generate and verify participation certificates.
- To implement secure user authentication.
- To enforce role-based access control for students, organizers and administrators.
- To apply AI-assisted coding, conventional coding and AI-assisted refactoring during software development.
- To validate the application through automated testing and security scanning.

### 3. Technology Stack

| Component | Technology |
|---|---|
| Programming language | Python |
| Backend framework | Django |
| REST API framework | Django REST Framework |
| Database | SQLite |
| PDF generation | ReportLab |
| Environment configuration | python-dotenv |
| Version control | Git |
| Source code hosting | GitHub |
| Development environment | Visual Studio Code |
| Security scanning | Bandit, pip-audit |
| API testing | Django REST Framework APIClient |

### 4. Project Repository

**GitHub:** https://github.com/arlad29/EventSphere

**Primary branch:** main

### 5. System Architecture

EventSphere follows a modular, service-oriented backend architecture using Django REST Framework.

The application is divided into five Django applications:

1. Accounts: Authentication and authorization.
2. Events: Event creation and management.
3. Registrations: Student event registration.
4. Attendance: Attendance recording and management.
5. Certificates: Certificate issuance, PDF generation and verification.

#### 5.1 Architecture Diagram

```text
             Users
               |
       Student / Organizer /
           Administrator
               |
       Authentication Layer
               |
       Authorization (RBAC)
               |
        Django REST Framework
               |
    +----------+----------+
    |          |          |
  Events   Registrations  Accounts
    |          |
    |       Attendance
    |          |
    +------ Certificates
               |
          SQLite Database
               |
        ReportLab PDF
        Generation

6. Authentication and Authorization
        EventSphere implements authentication using Django's session-based authentication mechanism.
6.1 Authentication Features
- User registration.
- User login.
- User logout.
- Authenticated user profile.
- Password change with current-password verification.
- Django password validation.

6.2 Role-Based Access Control
The application implements three user roles:
Operation	Student	Organizer	Admin
Browse published events	Yes	Yes	Yes
Register for events	Yes	No	No
Create events	No	Yes	Yes
Manage own events	No	Yes	Yes
View relevant registrations	Own	Own events	All
Manage attendance	No	Own events	All
Issue certificates	No	Own events	All
Manage users	No	No	Yes
Authorization is enforced at the API level using authentication checks and custom permission classes.

Organizers are restricted to managing their own events, attendance and certificates.

### 7. Implementation of Priority Services

#### 7.1 Event Management Service

The Event Management Service allows organizers and administrators to manage college events.

**Implemented features:**
- Create new events.
- Update event details.
- Publish and cancel events.
- Define event venue, dates and registration deadlines.
- Set maximum participant capacity.
- Display published events to students.
- Restrict event modification to authorized organizers and administrators.

**Technology:** Django ModelViewSet, serializers and custom permissions.

#### 7.2 Event Registration Service

The Event Registration Service allows students to register for published college events.

**Implemented features:**
- View available events.
- Register for published events.
- Prevent duplicate active registrations.
- Validate registration deadlines.
- Enforce event participant capacity.
- Display registration history.
- Restrict students to viewing their own registrations.

Database transactions and row locking are used during registration to help prevent capacity-related race conditions.

#### 7.3 Attendance Management Service

The Attendance Management Service enables organizers and administrators to record student attendance.

**Implemented features:**
- View attendance records for authorized events.
- Mark students as PRESENT or ABSENT.
- Prevent duplicate attendance records.
- Record the user marking attendance.
- Store attendance timestamps and remarks.
- Restrict organizers to their own events.

A one-to-one relationship between Registration and Attendance prevents multiple attendance records for the same registration.

#### 7.4 Certificate Management Service

The Certificate Management Service generates participation certificates for eligible students.

**Implemented features:**
- Verify student attendance eligibility.
- Issue certificates to students marked PRESENT.
- Prevent duplicate certificate issuance.
- Generate downloadable PDF certificates.
- Assign a unique UUID to every certificate.
- Provide a public certificate verification endpoint.

ReportLab is used for PDF generation.

The public verification endpoint returns certificate authenticity information, including the student, event and certificate identifier.

### 8. API Endpoint Summary

| Service | Endpoint | Method | Purpose |
|---|---|---|---|
| Authentication | /api/auth/register/ | POST | Register user |
| Authentication | /api/auth/login/ | POST | Login |
| Authentication | /api/auth/logout/ | POST | Logout |
| Authentication | /api/auth/profile/ | GET | View profile |
| Authentication | /api/auth/change-password/ | POST | Change password |
| Events | /api/events/ | GET, POST | List and create events |
| Events | /api/events/{id}/ | GET, PUT, PATCH, DELETE | Manage event |
| Registrations | /api/registrations/ | GET, POST | View and create registrations |
| Attendance | /api/attendance/ | GET, POST | View and mark attendance |
| Certificates | /api/certificates/ | GET, POST | View and issue certificates |
| Certificates | /api/certificates/{id}/download/ | GET | Download PDF |
| Verification | /api/verify-certificate/{uuid}/ | GET | Verify certificate |

### 9. Software Development Methodology

The EventSphere project applies three software development approaches:

1. AI-assisted coding.
2. Conventional coding.
3. AI-assisted refactoring.

#### 9.1 AI-Assisted Coding

AI coding assistance was used during the development of selected application components.

The development process involved:
- Understanding functional requirements.
- Preparing implementation instructions.
- Generating or improving code with AI assistance.
- Reviewing generated code.
- Executing the application.
- Validating functionality through tests.

Selected services:
- Event Management Service.
- Certificate Management Service.

#### 9.2 Conventional Coding

Conventional coding involves manually implementing application logic without relying on AI to generate the implementation.

The developer is responsible for:
- Designing the implementation.
- Writing the source code.
- Debugging errors.
- Implementing validation rules.
- Testing application behaviour.

Selected services:
- Event Registration Service.
- Authentication and Authorization Service.

#### 9.3 AI-Assisted Refactoring

AI-assisted refactoring involves improving existing code with AI assistance without changing its intended functionality.

The process includes:
- Reviewing existing implementation.
- Identifying duplicated or complex code.
- Requesting improvement suggestions.
- Reviewing proposed changes.
- Executing regression tests.
- Comparing behaviour before and after refactoring.

Selected service:
- Attendance Management Service.

#### 9.4 Development Approach Comparison

| Development approach | Main benefit | Validation |
|---|---|---|
| AI-assisted coding | Faster implementation and coding suggestions | Code review and automated tests |
| Conventional coding | Direct developer control over implementation | Manual review and automated tests |
| AI-assisted refactoring | Improved readability and maintainability | Regression testing |

#### 9.5 Human Supervision

AI-generated code is not automatically assumed to be correct or secure.

The developer reviews the generated implementation, checks authorization rules, validates business logic and executes automated tests before accepting changes.

## 10. Testing Strategy and Results

### 10.1 Testing Approach

The EventSphere project was tested using Django's built-in testing framework and Django REST Framework's APIClient. Automated test cases were developed to verify service functionality, business rules, authentication, authorization, and access restrictions.

The tests cover both successful operations and invalid requests to ensure that the application behaves correctly under different conditions.

### 10.2 Test Execution Results

The following automated test cases were implemented:

| Module | Test Cases | Result |
|---|---:|---|
| Authentication and Authorization | 5 | Passed |
| Event Management | 1 | Passed |
| Registration Management | 6 | Passed |
| Attendance Management | 3 | Passed |
| Certificate Management | 7 | Passed |
| **Total** | **22** | **22 Passed** |

### 10.3 Important Test Scenarios

**Authentication and Authorization**
- Verify successful student registration.
- Verify successful and unsuccessful login.
- Verify that unauthenticated users cannot access protected profile information.

**Event Management**
- Verify that students cannot create events.
- Verify that authorized organizers and administrators can manage events.

**Registration Management**
- Verify registration for published events.
- Prevent duplicate registrations.
- Reject registration for draft events and events past their registration deadline.
- Prevent registration when event capacity is full.
- Verify that students can access only their own registrations.

**Attendance Management**
- Verify that students cannot mark attendance.
- Verify that administrators can mark attendance.
- Prevent duplicate attendance records.

**Certificate Management**
- Verify certificate issuance for students marked present.
- Reject certificate issuance when attendance is absent or unavailable.
- Prevent duplicate certificate issuance.
- Verify valid and invalid certificates through the public verification API.
- Verify organizer-level access restrictions.

### 10.4 Test Summary

The complete automated test suite was executed using:

`python manage.py test`

The result was:

- Total tests discovered: 22
- Tests passed: 22
- Tests failed: 0
- Tests with errors: 0

The successful execution indicates that the implemented services satisfy the tested functional and access-control requirements.

## 11. Security Validation

Security analysis was performed using Bandit and pip-audit to identify potential security issues in the application source code and its dependencies.

### 11.1 Static Code Analysis Using Bandit

Bandit was used to scan the Python source code for common security issues.

**Production code scan:**
- Tool: Bandit 1.9.4
- Source directories: accounts, events, registrations, attendance, certificates and config
- Lines of code scanned: 1,067
- Security findings: 0

**Full project scan:**
- Total findings: 15
- Severity: Low
- Finding types: B105 and B106
- These findings relate to hardcoded password strings in automated test fixtures.
- Medium-severity findings: 0
- High-severity findings: 0

The production application code scan reported no findings.

### 11.2 Dependency Vulnerability Analysis Using pip-audit

The pip-audit tool was used to check installed Python dependencies against known vulnerability information.

The scan identified one unresolved dependency vulnerability:

- Package: Pillow
- Installed version: 13.0.0
- Vulnerability ID: CVE-2026-137940
- Status: Unresolved at the time of testing.

Pillow is retained because ReportLab uses the PIL package internally. Removing Pillow caused application startup and test execution to fail.

The configured Python package index did not provide a verified fixed version during this assessment. Therefore, the dependency was retained and the vulnerability is documented as an open security risk.

The application source code does not directly use ImageMath or Image.open. However, this does not eliminate the risk associated with the vulnerable dependency.

### 11.3 Security Measures Implemented

The following security measures are implemented in EventSphere:

1. Password hashing through Django's authentication framework.
2. Role-based access control for students, organizers and administrators.
3. Authentication requirements for protected API endpoints.
4. Object-level authorization to restrict organizers to their own events.
5. Password validation during registration and password changes.
6. Public certificate verification using unique UUID identifiers.
7. Environment variables for storing the Django secret key and configuration.
8. Exclusion of the `.env` file from Git version control.

### 11.4 Security Assessment Summary

The Bandit production-code scan reported zero security findings. The full project scan reported 15 low-severity findings related to test passwords, with no medium- or high-severity findings.

The dependency scan identified one unresolved Pillow vulnerability. This issue requires monitoring and remediation when a verified fixed release becomes available.

## 12. Limitations and Future Enhancements

### 12.1 Current Limitations

Although the core EventSphere services have been implemented and tested, some limitations remain:

1. **Frontend Interface:** The current implementation primarily provides REST APIs. A dedicated user-friendly web or mobile frontend has not yet been developed.
2. **Database:** SQLite is used for development and testing. A production deployment would benefit from a database such as PostgreSQL.
3. **Registration Reuse:** A student cannot register again for the same event after cancelling an existing registration because the database enforces a unique student-event combination.
4. **Attendance Verification:** Attendance is marked through authorized API operations. QR-code-based attendance verification is not implemented.
5. **Notifications:** Automated email or SMS notifications for registration, event updates and certificate issuance are not implemented.
6. **Dependency Security:** The identified Pillow dependency vulnerability remains unresolved and requires a verified upstream fix.

### 12.2 Future Enhancements

The following enhancements can improve EventSphere:

1. Develop a responsive web frontend for students, organizers and administrators.
2. Integrate PostgreSQL for production database management.
3. Implement QR-code-based attendance tracking.
4. Add email notifications for event registration and certificate issuance.
5. Improve registration cancellation and re-registration functionality.
6. Add event search, filtering and reporting dashboards.
7. Deploy the application on a cloud platform with HTTPS and production security settings.
8. Update vulnerable dependencies when verified security fixes become available.

## 13. Conclusion

EventSphere was developed as a college event and participation management system using Django and Django REST Framework.

The project implements four priority services: Event Management, Registration Management, Attendance Management and Certificate Management, together with Authentication and Authorization.

Role-based access control ensures that students, organizers and administrators have appropriate permissions. The certificate service supports PDF certificate generation and public certificate verification.

The application was validated using 22 automated test cases, all of which passed. Static code analysis using Bandit reported no findings in production code. Dependency analysis identified one unresolved Pillow vulnerability, which has been documented for future remediation.

The project provided practical experience in REST API development, database modelling, authentication, authorization, automated testing, security analysis and AI-assisted software engineering.

**GitHub Repository:** https://github.com/arlad29/EventSphere

## 13. Practical Implementation Evidence

This section presents screenshots captured during the manual testing of the EventSphere REST API using the Django REST Framework Browsable API.

### 13.1 User Registration and Authentication

The registration API successfully creates a new student account. The login API authenticates registered users and returns their profile information and assigned role.

**Evidence:**
- Successful student registration (HTTP 201 Created).
- Successful student login (HTTP 200 OK).
- Invalid login credentials rejected.
- User profile retrieved successfully.
- Logout completed successfully.

### 13.2 Password Management

The change-password endpoint is protected and requires authentication. An unauthenticated request is rejected with HTTP 403 Forbidden. The endpoint accepts POST requests rather than GET requests.

### 13.3 Event Registration

A student can view available registrations and register for published events. The registration service enforces event eligibility and prevents duplicate registrations.

**Evidence:**
- Student registration list retrieved successfully.
- Registration details display the student, event and registration status.

### 13.4 Attendance Management and Authorization

Attendance management is restricted to organizers and administrators.

**Evidence:**
- Student access to the attendance API rejected with HTTP 403 Forbidden.
- Administrator successfully marked a student's attendance as PRESENT (HTTP 201 Created).
- Duplicate attendance entry rejected with HTTP 400 Bad Request.

### 13.5 Certificate Issuance and Verification

The certificate service allows authorized users to issue certificates only to students whose attendance is marked PRESENT.

**Evidence:**
- Administrator successfully issued a certificate.
- Duplicate certificate issuance rejected with HTTP 400 Bad Request.
- Public certificate verification returned `valid: true`.
- Certificate PDF generation was manually verified.

### 13.6 Development Environment and Version Control

The application was developed using Visual Studio Code and Django. Git was initialized to track source-code changes, and the project was pushed to GitHub.

**Evidence:**
- Django URL configuration in Visual Studio Code.
- Test files maintained for individual application modules.
- Git repository initialization and project version control.

### 13.7 Overall Observation

Manual API testing demonstrated that the main EventSphere services operate as expected. Authentication, role-based authorization, event registration, attendance marking, certificate issuance and public certificate verification were validated through the REST API interface.

Automated testing was also performed separately, with the final test suite passing 22 tests.