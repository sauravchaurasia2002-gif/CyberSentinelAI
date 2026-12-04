import os
import streamlit as st
import requests


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="CyberSentinel AI",
    page_icon="🛡️",
    layout="wide"
)

API_URL = os.getenv("API_URL", "http://127.0.0.1:8000")


# ==========================================
# SESSION STATE
# ==========================================

if "token" not in st.session_state:
    st.session_state.token = None

if "user" not in st.session_state:
    st.session_state.user = None

if "chat_messages" not in st.session_state:
    st.session_state.chat_messages = []


def get_headers():
    return {
        "Authorization": f"Bearer {st.session_state.token}"
    }


# ==========================================
# APPLICATION HEADER
# ==========================================

st.title("🛡️ CyberSentinel AI")

st.subheader(
    "Autonomous Cybersecurity Threat Detection "
    "& Incident Response Platform"
)

st.divider()


# ==========================================
# BACKEND HEALTH CHECK
# ==========================================

try:
    response = requests.get(
        f"{API_URL}/health",
        timeout=5
    )

    if response.status_code == 200:
        st.success("FastAPI Backend Connected")
    else:
        st.warning("FastAPI Backend returned an unexpected response.")

except requests.exceptions.RequestException:
    st.error("Backend is not available. Start your FastAPI server.")


# ==========================================
# LOGIN SECTION
# ==========================================

if not st.session_state.token:

    st.header("Login")

    with st.form("login_form"):

        email = st.text_input("Email")

        password = st.text_input(
            "Password",
            type="password"
        )

        login_button = st.form_submit_button("Login")

    if login_button:

        try:
            response = requests.post(
                f"{API_URL}/auth/login",
                json={
                    "email": email,
                    "password": password
                },
                timeout=10
            )

            if response.status_code == 200:

                st.session_state.token = response.json()["access_token"]

                profile_response = requests.get(
                    f"{API_URL}/users/me",
                    headers=get_headers(),
                    timeout=10
                )

                if profile_response.status_code == 200:

                    st.session_state.user = profile_response.json()

                    st.success("Login successful!")
                    st.rerun()

                else:
                    st.session_state.token = None
                    st.session_state.user = None

                    st.error("Unable to load user profile.")

            else:
                st.error("Invalid email or password.")

        except requests.exceptions.RequestException as error:
            st.error(f"Connection error: {error}")


# ==========================================
# AUTHENTICATED DASHBOARD
# ==========================================

else:

    user = st.session_state.user

    if not user:
        st.session_state.token = None
        st.rerun()

    # --------------------------------------
    # USER PROFILE AND LOGOUT
    # --------------------------------------

    col1, col2 = st.columns([3, 1])

    with col1:
        st.success(f"Welcome, {user['name']}!")

        st.write(f"**Email:** {user['email']}")
        st.write(f"**Role:** {user['role']}")

    with col2:

        if st.button("Logout"):
            st.session_state.token = None
            st.session_state.user = None
            st.rerun()

    st.divider()

    # ======================================
    # SECURITY EVENT MANAGEMENT
    # ======================================

    st.header("🔍 Security Event Management")

    if st.button("Refresh Security Events"):
        st.rerun()

    try:
        response = requests.get(
            f"{API_URL}/security-events/",
            headers=get_headers(),
            timeout=10
        )

        if response.status_code == 200:

            events = response.json()

            st.metric(
                "Total Security Events",
                len(events)
            )

            if events:

                for event in events:

                    with st.container(border=True):

                        col1, col2 = st.columns([3, 1])

                        with col1:

                            st.subheader(
                                f"Event #{event['id']} - "
                                f"{event['event_type']}"
                            )

                            st.write(
                                f"**Username:** "
                                f"{event.get('username') or 'N/A'}"
                            )

                            st.write(
                                f"**Source IP:** "
                                f"{event.get('source_ip') or 'N/A'}"
                            )

                            st.write(
                                f"**Description:** "
                                f"{event.get('description') or 'N/A'}"
                            )

                        with col2:

                            st.write("**Status**")
                            st.info(event["status"])

            else:
                st.info("No security events found.")

        else:
            st.error(
                f"Unable to retrieve events: "
                f"{response.status_code} - {response.text}"
            )

    except requests.exceptions.RequestException as error:
        st.error(f"Connection error: {error}")

    # --------------------------------------
    # CREATE SECURITY EVENT
    # Admin and Security Analyst only
    # --------------------------------------

    if user["role"] in ["Admin", "Security Analyst"]:

        st.divider()

        st.subheader("Create Security Event")

        with st.form("event_form"):

            username = st.text_input("Username")

            event_type = st.text_input("Event Type")

            source_ip = st.text_input("Source IP")

            event_status = st.selectbox(
                "Event Status",
                ["Success", "Failed", "Suspicious"]
            )

            description = st.text_area("Description")

            submit_event = st.form_submit_button(
                "Create Security Event"
            )

        if submit_event:

            if not event_type.strip():

                st.warning("Event type is required.")

            else:

                try:
                    event_response = requests.post(
                        f"{API_URL}/security-events/",
                        headers=get_headers(),
                        json={
                            "username": username or None,
                            "event_type": event_type,
                            "source_ip": source_ip or None,
                            "status": event_status,
                            "description": description or None
                        },
                        timeout=10
                    )

                    if event_response.status_code in [200, 201]:

                        # Get the complete response from FastAPI.
                        result = event_response.json()

                        st.success(
                            f"Security event #{result.get('id')} created successfully!"
                        )

                        st.divider()

                        st.subheader("🔍 Detection Results")

                        # ======================================
                        # ML DETECTION ANALYSIS
                        # ======================================

                        with st.expander(
                                "🤖 Machine Learning Detection",
                                expanded=True
                        ):

                            ml_result = result.get("ml_analysis") or {}

                            if ml_result.get("success"):

                                security_analysis = ml_result.get(
                                    "security_analysis", {}
                                )

                                prediction = security_analysis.get(
                                    "prediction", "N/A"
                                )

                                is_anomaly = security_analysis.get(
                                    "is_anomaly", False
                                )

                                anomaly_score = security_analysis.get(
                                    "anomaly_score", "N/A"
                                )

                                threshold = security_analysis.get(
                                    "threshold", "N/A"
                                )

                                st.write("**Prediction:**", prediction)

                                if is_anomaly:
                                    st.error("Potential anomaly detected!")
                                else:
                                    st.success("Normal activity detected.")

                                col1, col2 = st.columns(2)

                                with col1:
                                    st.metric(
                                        "Anomaly Score",
                                        anomaly_score
                                    )

                                with col2:
                                    st.metric(
                                        "Detection Threshold",
                                        threshold
                                    )

                            else:

                                st.warning(
                                    ml_result.get(
                                        "message",
                                        "ML analysis unavailable."
                                    )
                                )

                        # ======================================
                        # RULE-BASED DETECTION ANALYSIS
                        # ======================================

                        with st.expander(
                                "🛡️ Rule-Based Detection",
                                expanded=True
                        ):

                            rule_result = result.get("rule_analysis") or {}

                            if rule_result.get("success"):

                                st.success(
                                    "Rule-based analysis completed successfully."
                                )

                                threats = rule_result.get(
                                    "threats_detected", []
                                )

                                if threats:

                                    st.write("### Detected Threats")

                                    for index, threat in enumerate(
                                            threats,
                                            start=1
                                    ):
                                        st.error(
                                            f"Threat #{index}: "
                                            f"{threat.get('threat_type', 'Unknown')}"
                                        )

                                        st.write(
                                            "**Username:**",
                                            threat.get("username") or "N/A"
                                        )

                                        st.write(
                                            "**Source IP:**",
                                            threat.get("source_ip") or "N/A"
                                        )

                                        st.write(
                                            "**Severity:**",
                                            threat.get("severity", "N/A")
                                        )

                                        st.write(
                                            "**Description:**",
                                            threat.get("description", "N/A")
                                        )

                                else:

                                    st.info(
                                        "No rule-based threats detected."
                                    )

                                # Rule detection summary
                                col1, col2, col3 = st.columns(3)

                                col1.metric(
                                    "Threats Detected",
                                    rule_result.get("threat_count", 0)
                                )

                                col2.metric(
                                    "Incidents Created",
                                    rule_result.get("incidents_created", 0)
                                )

                                col3.metric(
                                    "Incidents Skipped",
                                    rule_result.get("incidents_skipped", 0)
                                )

                            else:

                                st.warning(
                                    rule_result.get(
                                        "message",
                                        "Rule-based analysis unavailable."
                                    )
                                )

                        # ======================================
                        # OVERALL INCIDENT SUMMARY
                        # ======================================

                        st.divider()

                        st.subheader("🚨 Incident Summary")

                        if result.get("incident_created"):

                            st.success(
                                "A new security incident was created."
                            )

                        elif result.get("incident_id"):

                            st.info(
                                "An existing incident was identified. "
                                "Duplicate creation was prevented."
                            )

                        else:

                            st.info(
                                "No incident was created for this event."
                            )

                        if result.get("incident_id"):
                            st.write(
                                "**Incident ID:**",
                                result["incident_id"]
                            )

                        st.info(
                            "Use the Refresh Security Events button "
                            "to update the event list."
                        )

                    else:
                        st.error(
                            f"Failed to create event: "
                            f"{event_response.text}"
                        )

                except requests.exceptions.RequestException as error:
                    st.error(f"Connection error: {error}")

    else:

        st.info(
            "Viewer access: You can view security events, "
            "but cannot create them."
        )

    # ======================================
    # INCIDENT MANAGEMENT
    # ======================================

    st.divider()

    st.header("🚨 Incident Management")

    st.write(
        "Monitor detected threats and manage security incidents."
    )

    # --------------------------------------
    # INCIDENT FILTERS
    # --------------------------------------

    st.subheader("Incident Filters")

    filter_col1, filter_col2 = st.columns(2)

    with filter_col1:

        selected_severity = st.selectbox(
            "Filter by Severity",
            ["All", "CRITICAL", "HIGH", "MEDIUM", "LOW"],
            key="incident_severity_filter"
        )

    with filter_col2:

        selected_status = st.selectbox(
            "Filter by Status",
            ["All", "New", "Investigating", "Resolved"],
            key="incident_status_filter"
        )

    incident_params = {}

    if selected_severity != "All":
        incident_params["severity"] = selected_severity

    if selected_status != "All":
        incident_params["incident_status"] = selected_status

    # --------------------------------------
    # FETCH INCIDENTS
    # --------------------------------------

    try:

        incident_response = requests.get(
            f"{API_URL}/incidents/",
            headers=get_headers(),
            params=incident_params,
            timeout=10
        )

        if incident_response.status_code == 200:

            incidents = incident_response.json()

            # ----------------------------------
            # INCIDENT SUMMARY
            # ----------------------------------

            total_incidents = len(incidents)

            critical_count = sum(
                1 for incident in incidents
                if incident["severity"] == "CRITICAL"
            )

            high_count = sum(
                1 for incident in incidents
                if incident["severity"] == "HIGH"
            )

            medium_count = sum(
                1 for incident in incidents
                if incident["severity"] == "MEDIUM"
            )

            low_count = sum(
                1 for incident in incidents
                if incident["severity"] == "LOW"
            )

            summary_col1, summary_col2, summary_col3, summary_col4 = (
                st.columns(4)
            )

            summary_col1.metric(
                "Total Incidents",
                total_incidents
            )

            summary_col2.metric(
                "Critical",
                critical_count
            )

            summary_col3.metric(
                "High",
                high_count
            )

            summary_col4.metric(
                "Medium",
                medium_count
            )

            st.divider()

            st.subheader("Detected Incidents")

            # ----------------------------------
            # DISPLAY INCIDENTS
            # ----------------------------------

            if incidents:

                for incident in incidents:

                    with st.container(border=True):

                        col1, col2 = st.columns([3, 1])

                        with col1:

                            st.subheader(
                                f"Incident #{incident['id']} - "
                                f"{incident['title']}"
                            )

                            st.write(
                                f"**Category:** "
                                f"{incident['threat_category']}"
                            )

                            st.write(
                                f"**Affected User:** "
                                f"{incident.get('affected_username') or 'N/A'}"
                            )

                            st.write(
                                f"**Source IP:** "
                                f"{incident.get('source_ip') or 'N/A'}"
                            )

                            st.write(
                                f"**Description:** "
                                f"{incident['description']}"
                            )

                        with col2:

                            st.write("**Severity**")

                            severity = incident["severity"]

                            if severity == "CRITICAL":
                                st.error(severity)

                            elif severity == "HIGH":
                                st.warning(severity)

                            else:
                                st.info(severity)

                            st.write("**Current Status**")
                            st.info(incident["status"])

                        # ------------------------------
                        # INCIDENT STATUS UPDATE
                        # Admin and Security Analyst only
                        # ------------------------------

                        if user["role"] in [
                            "Admin",
                            "Security Analyst"
                        ]:

                            status_options = [
                                "New",
                                "Investigating",
                                "Resolved"
                            ]

                            current_status = incident["status"]

                            selected_new_status = st.selectbox(
                                "Update Incident Status",
                                status_options,
                                index=status_options.index(
                                    current_status
                                ),
                                key=f"incident_status_{incident['id']}"
                            )

                            if st.button(
                                "Update Status",
                                key=f"update_incident_{incident['id']}"
                            ):

                                try:

                                    update_response = requests.patch(
                                        f"{API_URL}/incidents/"
                                        f"{incident['id']}/status",
                                        headers=get_headers(),
                                        json={
                                            "status": selected_new_status
                                        },
                                        timeout=10
                                    )

                                    if update_response.status_code == 200:

                                        st.success(
                                            "Incident status updated successfully!"
                                        )

                                        st.rerun()

                                    else:
                                        st.error(
                                            f"Update failed: "
                                            f"{update_response.status_code} "
                                            f"- {update_response.text}"
                                        )

                                except requests.exceptions.RequestException as error:
                                    st.error(
                                        f"Connection error: {error}"
                                    )

                        else:

                            st.caption(
                                "Viewer access: Read-only incident access. "
                                "You cannot update incident statuses."
                            )

            else:

                st.info(
                    "No incidents found for the selected filters."
                )

        else:

            st.error(
                f"Unable to retrieve incidents: "
                f"{incident_response.status_code} "
                f"- {incident_response.text}"
            )

    except requests.exceptions.RequestException as error:

        st.error(
            f"Incident API connection error: {error}"
        )




    # ==========================================
    # AI SECURITY ASSISTANT
    # Admin and Security Analyst only
    # ==========================================

    if user["role"] in ["Admin", "Security Analyst"]:

        st.divider()

        st.header("🤖 CyberSentinel AI Assistant")

        st.write(
            "Ask questions about security incidents, threats, "
            "security events, and defensive investigation steps."
        )

        # Display previous chat messages
        for message in st.session_state.chat_messages:

            with st.chat_message(message["role"]):
                st.markdown(message["content"])

        # Chat input
        question = st.chat_input(
            "Ask CyberSentinel AI a security question..."
        )

        if question:

            # Display and store user question
            st.session_state.chat_messages.append({
                "role": "user",
                "content": question
            })

            with st.chat_message("user"):
                st.markdown(question)

            # Send question to FastAPI
            with st.chat_message("assistant"):

                with st.spinner("Analyzing security data..."):

                    try:
                        response = requests.post(
                            f"{API_URL}/ai-assistant/ask",
                            headers=get_headers(),
                            json={"question": question},
                            timeout=90
                        )

                        if response.status_code == 200:

                            answer = response.json()["answer"]

                            st.markdown(answer)

                            st.session_state.chat_messages.append({
                                "role": "assistant",
                                "content": answer
                            })

                        elif response.status_code == 403:
                            st.error(
                                "You do not have permission to use the AI Assistant."
                            )

                        else:
                            st.error(
                                f"AI Assistant error: "
                                f"{response.status_code} - {response.text}"
                            )

                    except requests.exceptions.Timeout:
                        st.error(
                            "The AI Assistant request timed out. Please try again."
                        )

                    except requests.exceptions.RequestException:
                        st.error(
                            "Unable to connect to the AI Assistant API."
                        )

        if st.button("Clear Chat History"):
            st.session_state.chat_messages = []
            st.rerun()

    else:
        st.info(
            "AI Assistant access is available to Admin "
            "and Security Analyst users only."
        )

# ==========================================
# APPLICATION FOOTER
# ==========================================

st.divider()

st.caption(
    "CyberSentinel AI | Security Operations Center"
)
