
import streamlit as st
import requests
import html

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="LexiFind | Legal Intelligence",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# PREMIUM LEGALTECH STYLING
# ==========================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700&display=swap');

.stApp {
    background-color: #F5F6FA;
    color: #172840;
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

[data-testid="stAppViewContainer"] {
    background-color: #F5F6FA;
}

[data-testid="stHeader"] {
    background-color: #F5F6FA;
}

.block-container {
    padding-top: 3rem;
    padding-bottom: 3rem;
    max-width: 1400px;
}

/* Headings */

h1, h2, h3 {
    color: #14243D !important;
}

h1 {
    font-family: 'Playfair Display', Georgia, serif !important;
    font-weight: 700 !important;
}

h2, h3 {
    font-weight: 600 !important;
}

[data-testid="stCaptionContainer"] p {
    color: #64748B !important;
}

/* Sidebar */

[data-testid="stSidebar"] {
    background-color: #14243D;
    border-right: 1px solid #243751;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #D5B775 !important;
}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label {
    color: #E2E8F0 !important;
}

[data-testid="stSidebar"] hr {
    border-color: #34445B;
}

[data-testid="stSidebar"] .stButton > button {
    background-color: transparent;
    color: #E2E8F0;
    border: 1px solid transparent;
    text-align: left;
    justify-content: flex-start;
    border-radius: 8px;
    padding: 13px 16px;
    font-weight: 500;
}

[data-testid="stSidebar"] .stButton > button:hover {
    background-color: #263A54;
    border-color: #B89A55;
    color: #D5B775;
}

[data-testid="stSidebar"] .stButton > button[kind="primary"] {
    background-color: #2C405C;
    border-left: 4px solid #D5B775;
    color: #FFFFFF;
}

/* Metrics */

[data-testid="stMetric"] {
    background-color: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-top: 3px solid #B89A55;
    border-radius: 12px;
    padding: 22px;
    box-shadow: 0 4px 15px rgba(20,36,61,0.04);
}

[data-testid="stMetricLabel"] p {
    color: #64748B !important;
    font-size: 14px;
    font-weight: 500;
}

[data-testid="stMetricValue"] {
    color: #14243D !important;
    font-weight: 700;
}

/* Buttons */

.stButton > button,
.stFormSubmitButton > button,
.stDownloadButton > button {
    background-color: #14243D;
    color: #FFFFFF;
    border: 1px solid #14243D;
    border-radius: 8px;
    font-weight: 600;
    min-height: 44px;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover,
.stDownloadButton > button:hover {
    background-color: #B89A55;
    color: #14243D;
    border-color: #B89A55;
}

/* Inputs */

.stTextInput input,
.stTextArea textarea {
    background-color: #FFFFFF !important;
    color: #14243D !important;
    border-radius: 8px;
}

.stTextInput input::placeholder,
.stTextArea textarea::placeholder {
    color: #94A3B8 !important;
}

[data-testid="stFileUploaderDropzone"] {
    background-color: #FFFFFF;
    border: 2px dashed #C8B27D;
    border-radius: 12px;
    padding: 25px;
}

/* Expanders */

[data-testid="stExpander"] {
    background-color: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 10px;
}

/* Search highlighting */

mark {
    background-color: #F6E6B4;
    color: #14243D;
    padding: 2px 4px;
    border-radius: 3px;
}

/* Chat */

[data-testid="stChatMessage"] {
    background-color: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 12px;
    padding: 15px;
    margin-bottom: 12px;
}

[data-testid="stChatInput"] {
    border-radius: 12px;
}

/* Custom cards */

.hero-card {
    background: linear-gradient(120deg, #14243D, #263F60);
    border-radius: 16px;
    padding: 35px;
    margin-bottom: 24px;
    color: #FFFFFF;
}

.hero-card h1 {
    color: #FFFFFF !important;
    margin: 10px 0;
    font-size: 38px;
}

.hero-card p {
    color: #CBD5E1;
    font-size: 15px;
    line-height: 1.7;
}

.eyebrow {
    color: #D5B775;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 3px;
}

.section-label {
    color: #A18449;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 2px;
    margin-bottom: 8px;
}

.feature-card {
    background-color: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 12px;
    padding: 22px;
    height: 220px;
    box-sizing: border-box;
}

.feature-card h3 {
    font-size: 18px;
    margin-top: 8px;
}

.feature-card p {
    color: #64748B;
    font-size: 14px;
    line-height: 1.6;
}

.brand-name {
    color: #D5B775;
    font-family: 'Playfair Display', Georgia, serif;
    font-size: 32px;
    font-weight: 700;
}

.brand-subtitle {
    color: #A5B2C6;
    font-size: 10px;
    letter-spacing: 2px;
    margin-top: 5px;
}

.sidebar-footer {
    color: #94A3B8;
    font-size: 12px;
    line-height: 1.8;
}
[data-testid="stFileUploader"] label p {
    color: #14243D !important;
}

[data-testid="stFileUploaderDropzone"] {
    background-color: #FFFFFF !important;
    color: #14243D !important;
}

[data-testid="stFileUploaderDropzone"] small,
[data-testid="stFileUploaderDropzone"] span {
    color: #64748B !important;
}

[data-testid="stFileUploaderDropzone"] button {
    background-color: #14243D !important;
    color: #FFFFFF !important;
    border: none !important;
}

[data-testid="stFileUploaderDropzone"] button * {
    color: #FFFFFF !important;
}

[data-testid="stCaptionContainer"] p {
    color: #64748B !important;
}

[data-testid="stExpandSidebarButton"] svg,
[data-testid="collapsedControl"] svg {
    color: #14243D !important;
    fill: #14243D !important;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# SESSION STORAGE
# ==========================================

if "document" not in st.session_state:
    st.session_state.document = None

if "ai_messages" not in st.session_state:
    st.session_state.ai_messages = []

if "search_data" not in st.session_state:
    st.session_state.search_data = None

if "active_menu" not in st.session_state:
    st.session_state.active_menu = "Dashboard"


# ==========================================
# FETCH DOCUMENT LIBRARY
# ==========================================

documents = []
library_available = False

try:

    response = requests.get(
        f"{API_URL}/documents",
        timeout=10
    )

    response.raise_for_status()

    documents = response.json()
    library_available = True

except requests.RequestException:
    pass


total_documents = len(documents)

total_pages = sum(
    doc.get("total_pages", 0)
    for doc in documents
)

total_words = sum(
    doc.get("word_count", 0)
    for doc in documents
)


# ==========================================
# NAVIGATION FUNCTION
# ==========================================

def navigate(page):

    st.session_state.active_menu = page


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown("""
    <div class="brand-name">⚖ LexiFind</div>
    <div class="brand-subtitle">
        LEGAL DOCUMENT INTELLIGENCE
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("**WORKSPACE**")

    navigation = [
        ("🏛️  Dashboard", "Dashboard"),
        ("📁  Document Explorer", "Document Explorer"),
        ("🔍  Smart Search", "Smart Search"),
        ("✦  AI Assistant", "AI Assistant")
    ]

    for label, page in navigation:

        st.button(
            label,
            key=f"nav_{page}",
            use_container_width=True,
            type=(
                "primary"
                if st.session_state.active_menu == page
                else "secondary"
            ),
            on_click=navigate,
            args=(page,)
        )

    st.divider()

    st.markdown("""
    <div class="sidebar-footer">
        <b>LEXIFIND • V3.0</b><br>
        Intelligence meets law.<br>
        AI-powered research workspace.
    </div>
    """, unsafe_allow_html=True)


menu = st.session_state.active_menu


# ==========================================
# DASHBOARD
# ==========================================

if menu == "Dashboard":

    st.markdown("""
    <div class="hero-card">
        <div class="eyebrow">
            LEGAL RESEARCH WORKSPACE
        </div>
        <h1>Intelligence meets law.</h1>
        <p>
            Discover insights, manage legal documents
            and accelerate your research with
            AI-powered document intelligence.
        </p>
    </div>
    """, unsafe_allow_html=True)

    if not library_available:

        st.warning(
            "Document library is currently unavailable."
        )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Documents Processed",
        f"{total_documents:,}"
        if library_available else "Unavailable"
    )

    col2.metric(
        "Total Pages",
        f"{total_pages:,}"
        if library_available else "Unavailable"
    )

    col3.metric(
        "Words Extracted",
        f"{total_words:,}"
        if library_available else "Unavailable"
    )

    st.divider()

    st.markdown(
        '<div class="section-label">DOCUMENT INGESTION</div>',
        unsafe_allow_html=True
    )

    st.subheader("Upload a legal document")

    st.caption(
        "Upload a PDF to extract text, store it securely "
        "in your configured database and enable document search."
    )

    with st.container(border=True):

        uploaded_file = st.file_uploader(
            "Choose a PDF document",
            type=["pdf"],
            help="Maximum supported file size: 20 MB"
        )

        if uploaded_file is not None:

            col1, col2 = st.columns(2)

            col1.write(
                f"**File:** {uploaded_file.name}"
            )

            col2.write(
                f"**Size:** "
                f"{uploaded_file.size / 1024:.2f} KB"
            )

            if uploaded_file.size > 20 * 1024 * 1024:

                st.error(
                    "Maximum supported file size is 20 MB."
                )

            elif st.button(
                "Process Document",
                use_container_width=True
            ):

                with st.spinner(
                    "Extracting, storing and indexing document..."
                ):

                    files = {
                        "file": (
                            uploaded_file.name,
                            uploaded_file.getvalue(),
                            "application/pdf"
                        )
                    }

                    try:

                        response = requests.post(
                            f"{API_URL}/upload",
                            files=files,
                            timeout=120
                        )

                        if response.status_code == 200:

                            st.session_state.document = (
                                response.json()
                            )

                            st.rerun()

                        elif response.status_code == 409:

                            try:

                                detail = response.json().get(
                                    "detail",
                                    "Duplicate document detected."
                                )

                            except ValueError:

                                detail = "Duplicate document detected."

                            st.warning(detail)

                        else:

                            try:

                                detail = response.json().get(
                                    "detail",
                                    response.text
                                )

                            except ValueError:

                                detail = response.text

                            st.error(detail)

                    except requests.RequestException as e:

                        st.error(
                            f"Unable to process document: {e}"
                        )

    if st.session_state.document:

        document = st.session_state.document

        st.success(
            "Last processed document: "
            + document["filename"]
        )

        if document.get("search_status") == "indexed":

            st.caption(
                "Document successfully indexed for Smart Search."
            )

        elif document.get("search_status") == "pending":

            st.warning(
                "Document saved, but search indexing is pending."
            )

        with st.expander("View Extracted Text"):

            st.text_area(
                "Document Preview",
                document["data"]["full_text"],
                height=300,
                disabled=True
            )

    st.divider()

    st.markdown(
        '<div class="section-label">RESEARCH TOOLS</div>',
        unsafe_allow_html=True
    )

    st.subheader("Your intelligent workspace")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.markdown("""
        <div class="feature-card">
            <h3>📁 Document Library</h3>
            <p>
                Access, explore and download
                previously processed documents.
            </p>
        </div>
        """, unsafe_allow_html=True)

        st.button(
            "Explore Documents",
            key="open_library",
            use_container_width=True,
            on_click=navigate,
            args=("Document Explorer",)
        )

    with col2:

        st.markdown("""
        <div class="feature-card">
            <h3>🔍 Smart Search</h3>
            <p>
                Find relevant keywords and clauses
                across indexed documents.
            </p>
        </div>
        """, unsafe_allow_html=True)

        st.button(
            "Search Documents",
            key="open_search",
            use_container_width=True,
            on_click=navigate,
            args=("Smart Search",)
        )

    with col3:

        st.markdown("""
        <div class="feature-card">
            <h3>✦ AI Assistant</h3>
            <p>
                Ask questions and receive answers
                supported by retrieved document context.
            </p>
        </div>
        """, unsafe_allow_html=True)

        st.button(
            "Ask AI",
            key="open_ai",
            use_container_width=True,
            on_click=navigate,
            args=("AI Assistant",)
        )

    st.divider()

    st.subheader("Recent Documents")

    if documents:

        st.dataframe(
            [
                {
                    "Document": doc["filename"],
                    "Pages": doc.get("total_pages", 0),
                    "Words": doc.get("word_count", 0),
                    "Uploaded": str(
                        doc.get("uploaded_at", "")
                    )[:10]
                }
                for doc in documents[:5]
            ],
            use_container_width=True,
            hide_index=True
        )

    elif library_available:

        st.info("No documents uploaded yet.")


# ==========================================
# DOCUMENT EXPLORER
# ==========================================

elif menu == "Document Explorer":

    st.markdown(
        '<div class="section-label">DOCUMENT MANAGEMENT</div>',
        unsafe_allow_html=True
    )

    st.title("Document Explorer")

    st.caption(
        "Access and explore your complete document library."
    )

    if not library_available:

        st.error(
            "Unable to connect to the document library."
        )

    elif not documents:

        st.info("No documents uploaded yet.")

        st.button(
            "Upload a Document",
            on_click=navigate,
            args=("Dashboard",)
        )

    else:

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Stored Documents",
            f"{total_documents:,}"
        )

        col2.metric(
            "Total Pages",
            f"{total_pages:,}"
        )

        col3.metric(
            "Total Words",
            f"{total_words:,}"
        )

        st.divider()

        st.subheader("Document Library")

        search_name = st.text_input(
            "Find a document",
            placeholder="Search by document name..."
        )

        filtered_documents = [
            doc for doc in documents
            if search_name.lower()
            in doc["filename"].lower()
        ]

        if not filtered_documents:

            st.warning(
                "No matching documents found."
            )

        else:

            st.caption(
                f"Showing {len(filtered_documents)} "
                f"of {total_documents} documents"
            )

            st.dataframe(
                [
                    {
                        "Document": doc["filename"],
                        "Pages": doc.get("total_pages", 0),
                        "Words": doc.get("word_count", 0),
                        "Uploaded": str(
                            doc.get("uploaded_at", "")
                        )[:10],
                        "Status": doc.get(
                            "status", "processed"
                        ).title()
                    }
                    for doc in filtered_documents
                ],
                use_container_width=True,
                hide_index=True
            )

            st.divider()

            st.subheader("Explore Document")

            document_map = {
                doc["_id"]: doc
                for doc in filtered_documents
            }

            selected_id = st.selectbox(
                "Select a document",
                options=list(document_map.keys()),
                format_func=lambda doc_id: (
                    document_map[doc_id]["filename"]
                    + " | "
                    + doc_id[-6:]
                )
            )

            try:

                with st.spinner("Retrieving document..."):

                    response = requests.get(
                        f"{API_URL}/documents/{selected_id}",
                        timeout=15
                    )

                    response.raise_for_status()

                    selected_document = response.json()

                st.subheader(
                    selected_document["filename"]
                )

                col1, col2 = st.columns(2)

                col1.metric(
                    "Pages",
                    selected_document.get(
                        "total_pages", 0
                    )
                )

                col2.metric(
                    "Words",
                    f"{selected_document.get('word_count', 0):,}"
                )

                st.caption(
                    "Uploaded: "
                    + str(
                        selected_document.get(
                            "uploaded_at", ""
                        )
                    )[:10]
                )

                st.divider()

                st.subheader("Document Contents")

                pages = selected_document.get(
                    "pages", []
                )

                for page in pages:

                    with st.expander(
                        f"Page {page['page_number']}"
                    ):

                        st.write(
                            page["text"]
                            or "No selectable text found."
                        )

                st.download_button(
                    label="Download Extracted Text",
                    data=selected_document.get(
                        "full_text", ""
                    ),
                    file_name=(
                        selected_document["filename"]
                        .rsplit(".", 1)[0] + ".txt"
                    ),
                    mime="text/plain",
                    use_container_width=True
                )

            except requests.RequestException as e:

                st.error(
                    f"Unable to retrieve document: {e}"
                )


# ==========================================
# SMART SEARCH
# ==========================================

elif menu == "Smart Search":

    st.markdown(
        '<div class="section-label">INTELLIGENT RETRIEVAL</div>',
        unsafe_allow_html=True
    )

    st.title("Smart Document Search")

    st.caption(
        "Discover relevant information across your "
        "indexed documents using Elasticsearch."
    )

    with st.container(border=True):

        with st.form("search_form"):

            query = st.text_input(
                "Search your documents",
                placeholder=(
                    "Search keywords, legal clauses, "
                    "terms or topics..."
                )
            )

            search_clicked = st.form_submit_button(
                "Search Documents",
                use_container_width=True
            )

    if search_clicked:

        st.session_state.search_data = None

        if not query.strip():

            st.warning(
                "Please enter a search query."
            )

        else:

            try:

                with st.spinner(
                    "Searching indexed documents..."
                ):

                    response = requests.get(
                        f"{API_URL}/search",
                        params={"q": query},
                        timeout=30
                    )

                    response.raise_for_status()

                    st.session_state.search_data = (
                        response.json()
                    )

            except requests.RequestException as e:

                st.error(
                    f"Search unavailable: {e}"
                )

    data = st.session_state.search_data

    if data is not None:

        st.divider()

        st.subheader(
            f"Results for: {data['query']}"
        )

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Matching Pages",
            data["total_results"]
        )

        col2.metric(
            "Search Time",
            f"{data['search_time_ms']} ms"
        )

        col3.metric(
            "Results Displayed",
            len(data["results"])
        )

        st.divider()

        if not data["results"]:

            st.info(
                "No matching documents found. "
                "Try a different keyword."
            )

        for number, result in enumerate(
            data["results"], start=1
        ):

            with st.container(border=True):

                st.caption(
                    f"SEARCH RESULT {number:02d}"
                )

                st.subheader(
                    result["filename"]
                )

                col1, col2 = st.columns(2)

                col1.caption(
                    f"Page {result['page_number']}"
                )

                col2.caption(
                    f"Relevance score: "
                    f"{result['score']:.2f}"
                )

                for highlight in result["highlights"]:

                    safe_text = html.escape(highlight)

                    safe_text = safe_text.replace(
                        "&lt;mark&gt;", "<mark>"
                    ).replace(
                        "&lt;/mark&gt;", "</mark>"
                    )

                    st.markdown(
                        safe_text,
                        unsafe_allow_html=True
                    )

                with st.expander("Document Details"):

                    st.write(
                        "Document ID:",
                        result["document_id"]
                    )

                    st.write(
                        "Page Number:",
                        result["page_number"]
                    )

    else:

        st.info(
            "Enter a keyword to begin searching "
            "your document collection."
        )


# ==========================================
# AI ASSISTANT
# ==========================================

elif menu == "AI Assistant":

    st.markdown(
        '<div class="section-label">GENERATIVE AI WORKSPACE</div>',
        unsafe_allow_html=True
    )

    st.title("LexiFind AI Assistant")

    st.caption(
        "Your document research companion, powered by "
        "Retrieval-Augmented Generation."
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("AI Model", "Llama 3.2")
    col2.metric("Retrieval", "Elastic")
    col3.metric("Inference", "Local")

    st.divider()

    if st.button("Clear Conversation"):

        st.session_state.ai_messages = []

        st.rerun()

    def display_message(message):

        avatar = (
            "👤"
            if message["role"] == "user"
            else "⚖️"
        )

        with st.chat_message(
            message["role"],
            avatar=avatar
        ):

            if message["role"] == "assistant":

                st.caption("LEXIFIND AI")

            st.markdown(
                message["content"]
            )

            if message.get("sources"):

                with st.expander(
                    "View Document References"
                ):

                    for source in message["sources"]:

                        st.write(
                            f"**Source "
                            f"{source['source_number']}**"
                        )

                        st.write(
                            source["filename"]
                        )

                        st.caption(
                            f"Page {source['page_number']}"
                        )

                        st.divider()

            if "response_time" in message:

                st.caption(
                    f"Generated in "
                    f"{message['response_time']} seconds"
                )

    if not st.session_state.ai_messages:

        st.markdown("""
        <div class="hero-card">
            <div class="eyebrow">
                AI-POWERED DOCUMENT RESEARCH
            </div>
            <h1>What would you like to discover?</h1>
            <p>
                Ask questions about your document collection,
                explore important information and understand
                complex legal terminology.
            </p>
        </div>
        """, unsafe_allow_html=True)

        st.subheader("Suggested Questions")

        col1, col2 = st.columns(2)

        with col1:

            st.markdown("""
            <div class="feature-card">
                <h3>Document Analysis</h3>
                <p>
                    What obligations are mentioned
                    in the agreement?
                </p>
            </div>
            """, unsafe_allow_html=True)

        with col2:

            st.markdown("""
            <div class="feature-card">
                <h3>Clause Discovery</h3>
                <p>
                    What are the termination and
                    confidentiality clauses?
                </p>
            </div>
            """, unsafe_allow_html=True)

    for message in st.session_state.ai_messages:

        display_message(message)

    question = st.chat_input(
        "Ask a question about your documents..."
    )

    if question and question.strip():

        user_message = {
            "role": "user",
            "content": question
        }

        st.session_state.ai_messages.append(
            user_message
        )

        display_message(user_message)

        try:

            with st.spinner(
                "Retrieving relevant document context "
                "and generating your answer..."
            ):

                response = requests.post(
                    f"{API_URL}/ask",
                    json={"question": question},
                    timeout=210
                )

                response.raise_for_status()

                data = response.json()

            assistant_message = {
                "role": "assistant",
                "content": data["answer"],
                "sources": data.get("sources", []),
                "response_time": data.get(
                    "response_time", 0
                )
            }

            st.session_state.ai_messages.append(
                assistant_message
            )

            st.rerun()

        except requests.RequestException as e:

            st.error(
                f"AI assistant unavailable: {e}"
            )

    st.divider()

    st.caption(
        "AI-generated answers may contain errors. "
        "Always verify information using the original "
        "documents. LexiFind does not provide legal advice."
    )
