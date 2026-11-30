<div align="center">

# 🔐 PasswordVault

### Password Management with Two-Factor Authentication

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![HTML](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![CSS](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)

![Authentication](https://img.shields.io/badge/Authentication-2FA-blue)
![Application](https://img.shields.io/badge/Application-Web_Based-purple)
![Domain](https://img.shields.io/badge/Domain-Password_Management-green)

**Password Management | User Authentication | Web Development**

</div>

---

## 📌 Project Overview

PasswordVault is a web-based password management application
developed using Python, Flask, and SQLite.

The application provides a centralized platform for users
to manage their credentials through a web interface.

It incorporates user registration, login, QR code-based
authenticator setup, and Time-Based One-Time Password
(TOTP) verification as an additional authentication layer.

The project focuses on password management, authentication,
database integration, and backend web application development.

---

## 🎯 Project Objectives

- Develop a web-based password management application.
- Implement user registration and authentication.
- Provide an additional authentication layer using TOTP.
- Enable QR code-based authenticator configuration.
- Provide a centralized password management dashboard.
- Store and manage application data using SQLite.
- Integrate frontend templates with a Flask backend.
- Explore practical authentication and security concepts.

---

## 🛠️ Tools & Technologies

| Technology | Purpose |
|---|---|
| Python | Backend application development |
| Flask | Web application framework |
| SQLite | Application database |
| HTML5 | Web page structure |
| CSS3 | User interface styling |
| Jinja2 | Flask template rendering |
| TOTP | Time-based authentication codes |
| QR Code | Authenticator application configuration |
| GitHub | Version control and project hosting |

---

## ✨ Key Features

| Feature | Description |
|---|---|
| User Registration | Create a new user account |
| User Login | Authenticate registered users |
| Two-Factor Authentication | Additional OTP verification |
| QR Code Setup | Configure an authenticator application |
| OTP Verification | Validate time-based authentication codes |
| Password Dashboard | View stored credential entries |
| Add Credentials | Add new password entries |
| Database Integration | Manage application data using SQLite |
| Web Interface | Navigate application features through web pages |

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[User] --> B[Web Interface]
    B --> C[Flask Application]

    C --> D[User Authentication]
    C --> E[Password Management]

    D --> F[Registration]
    D --> G[Login]
    D --> H[TOTP Verification]

    H --> I[Authenticator Application]

    E --> J[Password Dashboard]
    E --> K[Add Credentials]

    F --> L[(SQLite Database)]
    G --> L
    J --> L
    K --> L

    style A fill:#4479A1,color:#fff
    style C fill:#6C63FF,color:#fff
    style D fill:#198754,color:#fff
    style E fill:#00758F,color:#fff
    style L fill:#003B57,color:#fff
```

---

## 🔄 Application Workflow

```mermaid
flowchart TD
    A[Open PasswordVault] --> B{Existing Account?}

    B -->|No| C[User Registration]
    C --> D[QR Code Setup]
    D --> E[Configure Authenticator]
    E --> F[Login]

    B -->|Yes| F

    F --> G{Valid Credentials?}
    G -->|No| F
    G -->|Yes| H[Enter OTP]

    H --> I{Valid OTP?}
    I -->|No| H
    I -->|Yes| J[Password Dashboard]

    J --> K[View Credentials]
    J --> L[Add Credentials]
    L --> M[(SQLite Database)]
    M --> J

    style J fill:#198754,color:#fff
    style H fill:#E67E22,color:#fff
    style M fill:#003B57,color:#fff
```

---

## 🔑 Authentication System

PasswordVault uses account authentication and
Time-Based One-Time Password verification to
provide an additional layer of access control.

### Authentication Components

| Component | Purpose |
|---|---|
| Registration | Create a user account |
| Login | Verify account credentials |
| QR Code Setup | Configure TOTP authentication |
| Authenticator App | Generate time-based verification codes |
| OTP Verification | Validate the submitted authentication code |
| Dashboard | Provide access to password management features |

### Two-Factor Authentication Workflow

```mermaid
sequenceDiagram
    participant U as User
    participant F as Flask Application
    participant D as SQLite Database
    participant A as Authenticator App

    U->>F: Submit login credentials
    F->>D: Retrieve user information
    D-->>F: User information

    alt Valid credentials
        F-->>U: Request OTP
        A-->>U: Generate time-based OTP
        U->>F: Submit OTP

        alt Valid OTP
            F-->>U: Display dashboard
        else Invalid OTP
            F-->>U: Verification failed
        end

    else Invalid credentials
        F-->>U: Authentication failed
    end
```

---

## 📱 Application Modules

### 1. Home Page

The home page serves as the entry point to the
PasswordVault application.

- Application introduction.
- Navigation to registration.
- Navigation to login.

**Template:** `home.html`

### 2. User Registration

Provides an interface for creating a user account.

- User registration form.
- Account information submission.
- Authentication setup.

**Template:** `register.html`

### 3. User Login

Provides an interface for registered users to
authenticate using their account credentials.

**Template:** `login.html`

### 4. QR Code Configuration

Provides a QR code-based setup interface for
configuring a compatible authenticator application.

**Template:** `show_qr.html`

### 5. OTP Verification

Provides an interface for submitting a time-based
one-time password during authentication.

**Template:** `otp.html`

### 6. Password Dashboard

Provides a centralized interface for accessing
password management functionality.

- View credential entries.
- Navigate to the add-password interface.

**Template:** `dashboard.html`

### 7. Add Credentials

Provides an interface for adding credential
information to the password management application.

**Template:** `add.html`

---

## 🗄️ Database Management

SQLite is used as the application's database
management system.

The database supports the storage and retrieval
of application information required for user
authentication and password management.

```mermaid
flowchart LR
    A[Flask Backend] --> B[Database Operations]

    B --> C[User Information]
    B --> D[Authentication Information]
    B --> E[Credential Information]

    C --> F[(SQLite Database)]
    D --> F
    E --> F

    style F fill:#003B57,color:#fff
```

### Database Operations

- User account management.
- Authentication-related data retrieval.
- Credential information storage.
- Credential information retrieval.
- Integration with Flask application routes.

---

## 🎨 Frontend Development

The frontend is developed using HTML and CSS,
with Flask templates connecting the user interface
to backend application functionality.

| Page | Functionality |
|---|---|
| Home | Application landing page |
| Register | User account registration |
| Login | User authentication |
| QR Code | Authenticator configuration |
| OTP | Two-factor verification |
| Dashboard | Password management interface |
| Add Password | Credential entry form |

The application uses a centralized stylesheet
to manage the visual appearance of its web pages.

---

## ⚙️ Backend Development

The backend is implemented using Python and Flask.

The main application file manages the application's
routing, authentication workflow, database operations,
and template rendering.

### Backend Responsibilities

- HTTP request handling.
- Flask application routing.
- Form data processing.
- User authentication.
- OTP verification.
- Database interaction.
- Credential management.
- Dynamic template rendering.

**Main Application File:**

[View app.py](./PasswordVault-main/app.py)

---

## 📂 Project Structure

```text
PasswordVault/
│
├── PasswordVault-main/
│   │
│   ├── static/
│   │   └── style.css
│   │
│   ├── templates/
│   │   ├── .gitignore
│   │   ├── add.html
│   │   ├── dashboard.html
│   │   ├── home.html
│   │   ├── login.html
│   │   ├── otp.html
│   │   ├── register.html
│   │   └── show_qr.html
│   │
│   ├── app.py
│   └── overview.txt
│
└── README.md
```

### File Description

| File | Description |
|---|---|
| app.py | Main Flask application |
| style.css | Application stylesheet |
| home.html | Application landing page |
| register.html | User registration interface |
| login.html | User login interface |
| otp.html | OTP verification interface |
| show_qr.html | QR code configuration interface |
| dashboard.html | Password management dashboard |
| add.html | Credential entry interface |
| overview.txt | Original project overview |
| README.md | Project documentation |

---

## 🚀 Getting Started

### Prerequisites

- Python 3
- pip
- Git
- Web browser
- TOTP-compatible authenticator application

### Step 1 — Clone the Repository

```bash
git clone https://github.com/GadeAmeesha/PasswordVault.git
```

### Step 2 — Navigate to the Application Directory

```bash
cd PasswordVault/PasswordVault-main
```

### Step 3 — Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4 — Activate the Virtual Environment

**Windows PowerShell**

```powershell
.\venv\Scripts\Activate.ps1
```

**Linux or macOS**

```bash
source venv/bin/activate
```

### Step 5 — Install Dependencies

Install Flask and the commonly used TOTP and QR code
libraries if required by the application imports.

```bash
pip install flask pyotp "qrcode[pil]"
```

Review the imports in `app.py` and install any
additional dependencies required by the application.

### Step 6 — Run the Application

```bash
python app.py
```

### Step 7 — Open the Application

Open the local URL displayed in the terminal.

The default Flask development server URL is:

```text
http://127.0.0.1:5000
```

---

## 🖥️ Application Usage

1. Launch the Flask application.
2. Open the application in a web browser.
3. Register a new user account.
4. Configure the authenticator using the displayed QR code.
5. Log in using registered credentials.
6. Enter the generated OTP when requested.
7. Access the password management dashboard.
8. Add and view credential entries.

---

## 🧪 Functional Testing

The following scenarios can be used to validate
the application's functionality.

| Test Scenario | Expected Result |
|---|---|
| Application launch | Home page loads successfully |
| User registration | Valid account is registered |
| Valid login | Authentication proceeds successfully |
| Invalid login | Access is rejected |
| QR code generation | Authenticator setup QR code is displayed |
| Valid OTP | Verification succeeds |
| Invalid OTP | Verification fails |
| Expired OTP | Expired verification code is rejected |
| Dashboard access | Authenticated user can access dashboard |
| Add credentials | Valid credential entry is stored |
| View credentials | Stored entries are displayed |
| Unauthorized access | Protected functionality rejects unauthorized users |

These scenarios represent recommended functional
tests rather than verified execution results.

---

## 🔒 Security Considerations

PasswordVault is an educational password management
prototype.

Two-factor authentication provides an additional
authentication layer but does not independently
guarantee the security of stored credentials.

Before using the application with real credentials,
the following controls must be reviewed:

- Strong password hashing for user accounts.
- Authenticated encryption for stored credentials.
- Secure encryption key management.
- Secure Flask session configuration.
- Protection against SQL injection.
- Cross-Site Request Forgery protection.
- Login and OTP rate limiting.
- Protection of TOTP secret keys.
- HTTPS for deployed environments.
- Authorization checks for protected routes.

Do not commit passwords, database files containing
credentials, secret keys, or authenticator secrets
to a public repository.

---

## ⚠️ Project Limitations

- The application is intended for educational
  and local development purposes.
- Production-level security has not been established.
- SQLite is used for local database management.
- Security controls require implementation review
  and independent testing.
- Real or sensitive credentials should not be used
  until the application has been appropriately secured.

---

## 🔮 Future Enhancements

- [ ] Authenticated credential encryption
- [ ] Secure encryption key management
- [ ] Password strength checker
- [ ] Random password generator
- [ ] Credential editing and deletion
- [ ] Credential search and filtering
- [ ] Automatic session timeout
- [ ] Login attempt rate limiting
- [ ] Authentication activity logs
- [ ] Improved dashboard interface
- [ ] Automated unit and integration testing
- [ ] Comprehensive security testing
- [ ] Dependency requirements file
- [ ] Production deployment configuration

---

## 📝 Conclusion

PasswordVault demonstrates the development of a
web-based password management application using
Python, Flask, and SQLite.

The project combines frontend development,
backend programming, database management,
and two-factor authentication within a
single application architecture.

It provides a foundation for exploring password
management systems and authentication workflows.

---

<div align="center">

# 🔐 PasswordVault

**Password Management • Authentication • Web Development**

Developed by **Gade Ameesha**

![Made With](https://img.shields.io/badge/Made_With-Python_%26_Flask-3776AB?style=for-the-badge&logo=python&logoColor=white)

</div>
