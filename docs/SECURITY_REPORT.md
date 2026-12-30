# EventSphere – Security Assessment Report

## 1. Introduction

This report documents the security analysis performed on EventSphere, a College Event and Participation Management System developed using Django and Django REST Framework.

The assessment focused on static source-code analysis, dependency vulnerability detection, authentication, authorization and application-level security controls.

## 2. Security Testing Tools

| Tool | Version | Purpose |
|---|---|---|
| Bandit | 1.9.4 | Static security analysis of Python code |
| pip-audit | 2.10.1 | Detection of known Python dependency vulnerabilities |
| Django Authentication | 6.1.4 | User authentication and password management |
| Django REST Framework | 3.18.3 | API authentication and permission enforcement |

## 3. Bandit Static Code Analysis

Bandit was executed against the application source code.

### 3.1 Production Code Scan

Command:

```powershell
bandit -r accounts events registrations attendance certificates config -x "**/tests.py" -ll
```

Results:

| Parameter | Result |
|---|---:|
| Lines of code scanned | 1,067 |
| Findings | 0 |
| Medium-severity findings | 0 |
| High-severity findings | 0 |

**Observation:** No Bandit security findings were reported in the scanned production application code.

### 3.2 Full Project Scan

Command:

```powershell
bandit -r accounts events registrations attendance certificates config -ll
```

Results:

| Parameter | Result |
|---|---:|
| Total findings | 15 |
| Low-severity findings | 15 |
| Medium-severity findings | 0 |
| High-severity findings | 0 |

The 15 low-severity findings were B105 and B106 warnings associated with hardcoded password strings in automated test fixtures.

These are test credentials used for testing purposes, not production application credentials.

## 4. Dependency Vulnerability Analysis

The pip-audit tool was used to examine installed Python packages.

Command:

```powershell
pip-audit
```

### 4.1 Finding

| Parameter | Details |
|---|---|
| Package | Pillow |
| Installed Version | 13.0.0 |
| Vulnerability ID | CVE-2026-137940 |
| Status | Unresolved during assessment |

### 4.2 Analysis and Mitigation

Pillow is retained because ReportLab uses the PIL package internally. Removing Pillow caused application startup and test execution to fail.

An attempt was made to install a newer Pillow version, but the configured package index did not provide a verified fixed version during this assessment.

The application source code does not directly use ImageMath or Image.open. However, this does not remove the dependency vulnerability.

**Mitigation plan:**
1. Monitor official Pillow security advisories.
2. Update Pillow when a verified fixed release is available through the package index.
3. Run pip-audit again after updating dependencies.
4. Avoid processing untrusted image files until the dependency issue is resolved.

## 5. Application Security Controls

The following security controls are implemented:

| Security Control | Implementation |
|---|---|
| Password protection | Django password hashing |
| Authentication | Session-based authentication |
| Role-based access | Student, Organizer and Admin roles |
| Event authorization | Organizers can manage their own events |
| Registration access | Students can view their own registrations |
| Attendance authorization | Restricted to organizers and administrators |
| Certificate authorization | Restricted to authorized organizers and administrators |
| Password validation | Django password validators |
| Secret management | Environment variables using `.env` |
| Version-control protection | `.env` excluded through `.gitignore` |

## 6. Overall Security Assessment

The security assessment produced the following results:

| Assessment | Result |
|---|---|
| Bandit production scan | 0 findings |
| Bandit full project scan | 15 low-severity findings |
| Medium/high Bandit findings | 0 |
| pip-audit | 1 unresolved dependency vulnerability |
| Authentication and authorization | Implemented |
| Environment secret protection | Implemented |

## 7. Conclusion

EventSphere includes authentication, role-based authorization and service-level access restrictions.

Bandit reported no findings in the production application code. The low-severity findings in the full project scan were related to hardcoded passwords in test fixtures.

The dependency assessment identified an unresolved Pillow vulnerability. This issue has been documented as a security risk and requires remediation when a verified fixed version becomes available.

Regular dependency updates and security scans are recommended before production deployment.