
# Suspicious Login

## 1. Overview

A suspicious login is an authentication event that shows unusual or potentially unauthorized access to an account or system.

It may indicate compromised credentials, unauthorized access attempts, or abnormal user behavior.

A suspicious login does not automatically mean that an account has been compromised.

## 2. Common Indicators

- Login from an unfamiliar IP address.
- Login from an unusual geographical location.
- Multiple failed login attempts followed by success.
- Login at an unusual time.
- Access from an unfamiliar device.
- Multiple simultaneous sessions.
- Login activity inconsistent with normal user behavior.
- Repeated authentication attempts from unusual sources.

## 3. Possible Causes

- Stolen or leaked credentials.
- Password sharing.
- VPN or proxy usage.
- Legitimate travel or remote access.
- Compromised user devices.
- Automated unauthorized login attempts.
- Misconfigured authentication systems.

## 4. Investigation Procedure

### Step 1: Identify the Login Event

Record the username, source IP, timestamp, event status, and device information if available.

### Step 2: Review Login History

Compare the login with the user's previous authentication activity.

### Step 3: Analyze Source Information

Investigate the source IP and determine whether it is expected or associated with unusual activity.

### Step 4: Check Authentication Results

Determine whether the login succeeded or failed and review related authentication attempts.

### Step 5: Verify User Activity

Where appropriate, confirm with the account owner whether the login was legitimate.

### Step 6: Correlate Related Events

Check for privilege changes, unusual account activity, access to sensitive resources, or other security incidents.

## 5. Defensive Response

Depending on investigation findings:

- Reset compromised credentials.
- Enable multi-factor authentication.
- Revoke suspicious sessions.
- Temporarily restrict an account when necessary.
- Review access permissions.
- Investigate affected devices.
- Preserve relevant authentication logs.
- Escalate confirmed incidents to the security team.

## 6. Prevention Best Practices

- Enforce multi-factor authentication.
- Use strong and unique passwords.
- Monitor authentication patterns.
- Apply login rate limiting.
- Use risk-based authentication where appropriate.
- Maintain secure session management.
- Educate users about phishing.
- Review unusual login alerts regularly.

## 7. Severity Assessment

Severity depends on:

- Whether the login was successful.
- Whether credentials were compromised.
- Sensitivity of the affected account.
- Access to privileged resources.
- Evidence of unauthorized activity.
- Potential impact on business operations.

A login from an unfamiliar IP alone is insufficient to confirm an attack.

## 8. CyberSentinel AI Investigation Guidance

When analyzing a suspicious login, CyberSentinel AI should:

1. Retrieve the relevant security event from MySQL.
2. Identify the username, source IP, and event status.
3. Review related authentication events.
4. Explain possible reasons for the suspicious activity.
5. Retrieve relevant investigation procedures from the knowledge base.
6. Recommend defensive investigation steps.
7. Distinguish suspicious activity from confirmed compromise.
