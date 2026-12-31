# EventSphere screenshot index

The screenshots have been renamed by their visible content. Keep the Essential folder as the main submission evidence. Supplementary contains extra/duplicate views and screenshots that are not strong primary evidence.

**Essential screenshots: 20**

- `02_django_admin_dashboard.webp` — Django admin dashboard.
- `03_event_created_in_admin.webp` — Event visible in the Django admin event list.
- `04_admin_user_role_list.webp` — User list showing assigned roles.
- `05_event_api_list_response_admin.webp` — Event API list response in the browsable API.
- `12_student_event_api_list.webp` — Student view of the published event list.
- `16_registration_api_create_form.webp` — Registration API form before submission.
- `17_event_registration_success.webp` — Successful event registration response.
- `18_duplicate_registration_rejected.webp` — Duplicate registration rejected.
- `20_student_attendance_access_denied.webp` — Student is denied access to attendance management.
- `23_admin_mark_attendance_present.webp` — Organizer/admin attendance marking form.
- `24_duplicate_attendance_rejected.webp` — Duplicate attendance marking rejected.
- `26_certificate_issue_form.webp` — Certificate issuance form.
- `27_certificate_issued_successfully.webp` — Successful certificate issuance response.
- `28_duplicate_certificate_rejected.webp` — Duplicate certificate issuance rejected.
- `30_public_certificate_verification_success.webp` — Public certificate verification returns a valid certificate.
- `33_user_registration_success.webp` — Successful user registration response.
- `35_user_login_success.webp` — Successful login response.
- `36_authenticated_user_profile.webp` — Authenticated user profile response.
- `37_user_logout_success.webp` — Successful logout response.
- `41_vscode_url_configuration_and_checks.webp` — VS Code URL configuration and terminal validation.

**Supplementary screenshots: 22**

- `01_django_installation_success.webp` — Django welcome page confirming the development server is running.
- `06_event_api_create_form_prefilled.webp` — Event API create form with sample event details.
- `07_event_api_response_detail.webp` — Additional event API response view.
- `08_admin_add_student_form.webp` — Django admin add-user form.
- `09_admin_user_validation_message.webp` — Admin user form validation feedback.
- `10_admin_student_user_details.webp` — Django admin user details/edit page.
- `11_admin_login_failed_example.webp` — Failed admin login example; not needed as primary evidence.
- `13_event_api_metadata_response.webp` — Additional Event API metadata response.
- `14_event_api_response_format_menu.webp` — Browsable API response-format menu.
- `15_student_event_list_response.webp` — Another student event-list response view.
- `19_registration_list_after_submission.webp` — Registration list after submission.
- `21_login_failed_example.webp` — Failed login example; not needed as primary evidence.
- `22_attendance_list_empty_response.webp` — Attendance list before attendance is marked.
- `25_vscode_attendance_test_file.webp` — VS Code view of an application test file.
- `29_student_registration_list.webp` — Student registration list view.
- `31_registration_list_student_view.webp` — Additional student registration list response.
- `32_registration_endpoint_method_not_allowed.webp` — GET request to registration endpoint returns method-not-allowed; not primary evidence.
- `34_login_endpoint_method_not_allowed.webp` — GET request to login endpoint returns method-not-allowed; not primary evidence.
- `38_change_password_unauthenticated_denied.webp` — Unauthenticated change-password request is denied.
- `39_user_login_success_additional.webp` — Additional successful login response view.
- `40_change_password_get_method_not_allowed.webp` — GET request to change-password endpoint is not allowed; not proof of password change.
- `42_earlier_git_and_test_run_not_final.webp` — Earlier Git/test output; it shows an older test run, not the final 22-test result.

Important: `42_earlier_git_and_test_run_not_final.webp` shows an earlier test run, not the final 22 tests. Capture a fresh terminal screenshot showing `Ran 22 tests` and `OK` if you want test execution evidence. The change-password screenshots do not demonstrate a successful password change.

## Notification Management Service (Service 6)

**Additional essential screenshots: 5**

- `43_notification_demo_student_login.webp` — Successful login using the demonstration student account.
- `44_registration_notification_trigger.png` — Successful event registration (HTTP 201 Created), triggering notification creation.
- `45_registration_notification_list.webp` — Automatically generated registration notification displayed to the student.
- `46_notification_marked_read.webp` — Successful mark-as-read API response.
- `47_notification_read_status_verified.webp` — Notification list confirming `is_read` is true.

These screenshots demonstrate the complete registration notification workflow, including notification generation, retrieval and read-status update.
