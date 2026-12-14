# 🔐 VaultKey — Random Password Generator

A Python-based password generation application that creates customizable passwords using cryptographically secure randomness. VaultKey provides an interactive web interface built with Streamlit.

## Project Overview

VaultKey allows users to generate passwords according to their security and customization requirements.

Users can configure password length, select character categories, exclude ambiguous characters, and generate multiple passwords. The application also provides estimated entropy, password strength classification, and session-based password history with privacy controls.

## Features

- Cryptographically secure password generation using Python's `secrets` module.
- Customizable password length.
- Uppercase, lowercase, numbers and symbols selection.
- Option to exclude ambiguous characters.
- Automatic inclusion of every selected character category.
- Multiple password generation.
- Estimated password entropy.
- Password strength classification.
- Interactive Streamlit interface.
- Password history with masked display by default.
- Individual reveal/hide controls for history entries.
- Confirmation before clearing password history.
- Automated testing using pytest.

## Technologies Used

| Technology | Purpose                                   |
| ---------- | ----------------------------------------- |
| Python     | Core programming language                 |
| Streamlit  | Web application interface                 |
| Secrets    | Cryptographically secure random selection |
| Math       | Entropy calculation                       |
| Pytest     | Automated testing                         |
| CSS        | User interface styling                    |

## Project Structure

```text
Random-Password-Generator/
│
├── .streamlit/
│   └── config.toml
│
├── archive/
│   ├── main.py
│   └── password_generator.py
│
├── tests/
│   └── test_password_generator.py
│
├── app.py
├── password_logic.py
├── style.css
├── requirements.txt
├── README.md
└── .gitignore
```

### File Descriptions

- `app.py` – Streamlit application and user interface.
- `password_logic.py` – Password generation, validation and strength analysis.
- `style.css` – Custom application styling.
- `tests/test_password_generator.py` – Automated test cases.
- `requirements.txt` – Python dependencies.
- `.streamlit/config.toml` – Streamlit application configuration.
- `archive/` – Earlier command-line implementations retained for reference.

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project directory

```bash
cd Random-Password-Generator
```

### 3. Install dependencies

```bash
python3 -m pip install -r requirements.txt
```

### 4. Run the application

```bash
python3 -m streamlit run app.py
```

Open the local URL displayed in your terminal.

## Automated Testing

Run the test suite:

```bash
python3 -m pytest -v
```

The current test suite has 21 collected test cases covering:

- Password length validation.
- Character category inclusion.
- Ambiguous character exclusion.
- Invalid configuration handling.
- Insufficient password length.
- Multiple password generation.
- Invalid password counts and types.
- Entropy calculation.
- Password strength thresholds.
- Invalid input types.

**Latest verified result: 21 passed.**

## Security Considerations

- Uses Python's `secrets` module for secure random selection.
- Guarantees at least one character from every selected category.
- Supports ambiguous character exclusion.
- Validates password generation requirements.
- Password history is stored in Streamlit session state, not intentionally persisted to a database or file.
- History entries are masked by default and can be individually revealed or hidden.
- Clearing history requires confirmation.

**Important:** Masking is a visual privacy feature, not encryption. Passwords remain available in session memory. The entropy value is a pool-based estimate, not an exact entropy measurement, because the generation algorithm guarantees category inclusion.

This project has not undergone an independent security audit and should not be treated as a certified password manager.

## Future Enhancements

- Improved password strength estimation.
- Additional password policies.
- More comprehensive application-level tests.
- GitHub Actions continuous integration.
- Further accessibility and usability improvements.

## Author

Developed as a Python learning and software development project.

## License

Available for educational and learning purposes. Add an appropriate license file before distributing the project under a specific open-source license.
