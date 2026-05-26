# SecureGuard Analytics Engine

`SecureGuard` is a lightweight, zero-dependency DevOps and DevSecOps utility tool coded in Python. It evaluates the cryptographic complexity, structural configurations, and mathematical Shannon Entropy of API tokens, access credentials, and keys.

## 🚀 Key Features
- **Shannon Entropy Scoring**: Calculates character-frequency data density to mathematically distinguish between secure machine-generated keys and predictable human inputs.
- **Zero Dependencies**: Relies purely on internal standard libraries, ensuring instant portability in containerized pipelines.
- **Colorized UI CLI Dashboard**: Implements native ANSI escape rendering to output visual security graphs natively in modern shells.
- **Structured JSON Formatting**: Emits pipeline-compliant JSON payloads optimized to easily pipe directly to log managers or security SIEM tracking solutions.

## 📦 Run Locally
Ensure you have Python 3.7+ installed. Run the CLI tool:
```bash
python cli.py "d9A!kX82_mPqL923"