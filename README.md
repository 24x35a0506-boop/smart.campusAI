# SmartCampusAI 🏫

SmartCampusAI is a production-ready, modular, and enterprise-grade Streamlit web application. Designed for campus management, it integrates authentication, secure password hashing, custom styling (glassmorphism), interactive Plotly data visualizations, and an intelligent Campus AI assistant.

---

## 🚀 Key Features

*   **Secure Session Authentication**: Complete session management including login state preservation, secure logout, and page-routing guards.
*   **Bcrypt Hashing**: Passwords stored as secure cryptographic hashes inside a local JSON database. No plain passwords or raw secrets.
*   **Enterprise Dashboard**: Clean, responsive layout showcasing user demographics, department density, and account details.
*   **Interactive Analytics**: Data charts built with Plotly.
*   **Interactive Campus AI Assistant**: Dynamic campus Q&A assistant (resolves exam timings, libraries, wifi configs, parking).
*   **Glassmorphic Design**: Clean UI/UX with modern fonts, custom CSS hover cards, customized sidebar, and beautiful background elements.
*   **Cross-Platform Ready**: Fully optimized for one-click deployment on Streamlit Community Cloud, Render, Railway, or Docker environments.

---

## 📁 Project Structure

```text
SmartCampusAI/
│
├── app.py                      # Main entrypoint & page router
├── requirements.txt            # Project dependencies list
├── .env                        # Configuration secrets (local environment only)
├── .env.example                # Configuration blueprint template
├── README.md                   # Setup and usage guide
│
├── .streamlit/
│   └── config.toml             # Streamlit visual theme configuration
│
├── assets/
│   ├── logo.png                # App Brand Logo (Generated tech artwork)
│   ├── background.jpg          # Login backdrop (Abstract net design)
│   └── styles.css              # Custom styling overrides (cards, buttons, layout)
│
├── database/
│   ├── users.json              # Local JSON user registry database
│   └── settings.json           # Global system preferences database
│
├── pages/
│   ├── login.py                # User credentials verification page
│   ├── register.py             # User profile creation and validation form
│   └── dashboard.py            # Primary workspace containing metrics, charts, chatbot
│
└── utils/
    ├── auth.py                 # Core authentication state & page guards
    ├── database.py             # Safe, thread-locked database readers/writers
    ├── security.py             # Password hashes, validators & sanitization
    ├── helpers.py              # Visual UI helpers (custom metric cards)
    └── config.py               # Env configuration loader
```

---

## 🛠️ Local Installation & Setup

Follow these steps to run the application locally on your machine.

### Prerequisites

Ensure you have Python 3.8 or higher installed.

### 1. Clone or Copy the Repository
Place the folder in your desired local workspace.

### 2. Create and Activate a Virtual Environment

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**On macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
Install all package requirements defined in the dependencies file:
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Setup Environment Variables
Duplicate the `.env.example` file to create a `.env` file in the root directory:
```bash
copy .env.example .env
```
Inside `.env`, customize your API keys and security keys:
```env
API_KEY=campus_ai_secret_key_example_998877
APP_NAME=SmartCampusAI
SECRET_KEY=b91a78c1dfc6a3d90e2920d3f23458ef
```

### 5. Launch the Streamlit App
Run the application from the project root:
```bash
streamlit run app.py
```
The browser will automatically open at `http://localhost:8501`.

---

## 🔑 Demo Access Accounts

The local database (`database/users.json`) comes pre-populated with mock users for visual demonstration. You can sign in immediately using:

1.  **Student Profile**
    *   **Email**: `alice@campus.edu`
    *   **Password**: `password123`
2.  **Faculty Profile**
    *   **Email**: `rmiller@campus.edu`
    *   **Password**: `password123`
3.  **Staff Profile**
    *   **Email**: `sjenkins@campus.edu`
    *   **Password**: `password123`

---

## ☁️ Deployment Instructions

### Streamlit Community Cloud (Recommended)
1.  Push the project code to a public GitHub repository.
2.  Go to [share.streamlit.io](https://share.streamlit.io/) and connect your account.
3.  Select your repository, branch, and set `app.py` as the entry file.
4.  Expand the **Advanced Settings** and add your environment variables under **Secrets**:
    ```toml
    API_KEY = "your_production_api_key_here"
    APP_NAME = "SmartCampusAI"
    SECRET_KEY = "production_secret_key"
    ```
5.  Click **Deploy**.

### Render / Railway / Cloud Run
To deploy on other platforms (like Render or Railway), use the following configuration targets:
*   **Build Command**: `pip install -r requirements.txt`
*   **Start Command**: `streamlit run app.py --server.port $PORT --server.address 0.0.0.0`
*   **Environment Variables**: Ensure `API_KEY`, `APP_NAME`, and `SECRET_KEY` are registered in the hosting provider's management console.
