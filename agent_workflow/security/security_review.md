

# Security Agent Review Report



## Project

EventSphere



## Agent

Security Agent



## Review Status

Review completed with recommendations.



## 1. Authentication Security



- Django session authentication configured.

- CSRF middleware enabled.

- REST Framework requires authentication by default.

- Registration and login endpoints explicitly allow public access.

- Password validation uses Django password validators.

- Password changes require the current password.



## 2. Authorization Security



### Accounts

- Registration role is read-only.

- New accounts are explicitly assigned STUDENT.

- ADMIN role escalation attempt covered by an automated test.



### Events

- Public read access is permitted.

- Event creation and modification restricted to ORGANIZER and ADMIN.

- Organizers are restricted to their own events.



### Registrations

- Only STUDENT users can register.

- Students can view their own registrations.

- Organizers can view registrations for their own events.

- Admins can access all registrations.



### Attendance

- Attendance management restricted to ORGANIZER and ADMIN.

- Organizers are restricted to attendance for their own events.

- The marking user is recorded automatically.



### Certificates

- Certificate management restricted by role.

- Attendance is required before certificate issuance.

- Only PRESENT students are eligible.

- Duplicate certificate issuance is prevented.

- Certificate download uses protected object access.



### Notifications

- Authentication required.

- Users can access only their own notifications.

- Other users' notification records are inaccessible.

- Read and delete operations are restricted by ownership.



## 3. Security Testing Evidence



- Notification API tests: 5 passed.

- Registration tests: 7 passed.

- Account tests: 6 passed.

- Complete project test suite: 29 passed.

- Django system check: No issues.



## 4. Findings and Recommendations



1. Escape user-controlled text before inserting it into ReportLab PDF paragraphs.

2. Review the personal information exposed by public certificate verification.

3. Continue testing role-based access with different user roles.

4. Keep authentication and authorization tests in the regression suite.



## 5. Conclusion



The application implements authentication, role-based authorization, ownership restrictions and notification access controls.



The automated test suite passed all 29 tests.



The identified recommendations should be addressed and verified before declaring the application production-ready.



Security Agent Status: REVIEW COMPLETED




