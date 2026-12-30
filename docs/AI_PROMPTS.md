# EventSphere – AI-Assisted Development Record

## 1. Introduction

This document records the use of an AI coding assistant during the development of EventSphere.

ChatGPT was used as an AI-assisted development and learning tool to help understand requirements, design application components, implement backend functionality, review code and develop automated tests.

The developer reviewed the generated suggestions, made implementation decisions, executed commands and verified the application through testing.

The prompts below are representative examples of the development activities. They are not presented as verbatim historical chat transcripts.

## 2. AI-Assisted Coding

### 2.1 Event Management Service

**Objective:** Develop an event management REST API with role-based access control.

**Representative prompt:**

"Help me implement an Event Management service in Django REST Framework for EventSphere. Create the Event model, serializer, ViewSet and permission classes. Students should be able to view published events, while organizers and administrators should be able to create and manage events. Organizers must only modify their own events."

**AI assistance provided:**
- Suggested the Event model structure.
- Assisted with serializer and ViewSet implementation.
- Helped implement role-based permissions.
- Assisted with API testing.

### 2.2 Certificate Management Service

**Objective:** Generate, issue and verify participation certificates.

**Representative prompt:**

"Help me implement a Certificate Management service in Django REST Framework. A certificate should be issued only when the student has attended the event and is marked present. Prevent duplicate certificates, generate a downloadable PDF certificate using ReportLab and provide a public API to verify a certificate using its UUID."

**AI assistance provided:**
- Assisted with certificate model and serializer design.
- Helped implement certificate issuance rules.
- Assisted with PDF generation.
- Helped implement public certificate verification.
- Assisted with automated test scenarios.

## 3. Conventional Coding and Developer Implementation

The project also involved direct developer work, including:

1. Creating the Django project and application structure.
2. Configuring the Python virtual environment and installing dependencies.
3. Configuring environment variables and Git.
4. Creating and running database migrations.
5. Executing API requests and checking responses.
6. Running automated tests and investigating failures.
7. Reviewing generated code and making corrections.

AI assistance was also used during parts of the wider development process.