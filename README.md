# 🌐 Port Status Checker

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Project-Cybersecurity-purple" />
  <img src="https://img.shields.io/badge/Status-Completed-success" />
  <img src="https://img.shields.io/badge/Level-Beginner-orange" />
</p>

## 📌 About the Project

**Port Status Checker** is a simple Python-based cybersecurity tool that checks whether a specific TCP port is open or closed on a target system.

It uses Python's built-in Socket library to test network connectivity and displays the port status.

## 🎯 Project Objective

The main objective is to understand basic networking concepts, TCP connections, and how computers communicate through different ports.

## ✨ Features

- 🔍 Checks TCP port connectivity.
- 🟢 Identifies open ports.
- 🔴 Identifies closed ports.
- 🔢 Accepts port numbers from users.
- ⚠️ Validates port numbers (1–65535).
- ⚡ Uses socket programming.
- 💻 Simple command-line interface.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Socket | Network communication |
| VS Code | Development environment |

## 📚 Common Network Ports

| Port | Service |
|---|---|
| 21 | FTP |
| 22 | SSH |
| 80 | HTTP |
| 443 | HTTPS |
| 3306 | MySQL |

## ⚙️ How It Works

1. The user enters a port number.
2. The program validates the port number.
3. A TCP socket connection is attempted.
4. The program checks the connection result.
5. The status is displayed as OPEN or CLOSED.

## 🚀 How to Run

**Step 1:** Clone the repository.

```bash
git clone https://github.com/kavipriya0407/Port-Status-Checker.git
```

**Step 2:** Open the project folder.

```bash
cd Port-Status-Checker
```

**Step 3:** Run the Python program.

```bash
python port_checker.py
```

**Step 4:** Enter a port number when prompted.

## 💻 Sample Output

**Example 1 – Closed Port**

```text
===== PORT STATUS CHECKER =====
Enter port number: 443
Port 443 is CLOSED
```

**Example 2 – Invalid Port**

```text
===== PORT STATUS CHECKER =====
Enter port number: 65536
Invalid port number
```

*Note: Actual port status depends on the services running on the tested system.*

## 📂 Project Structure

```text
Port-Status-Checker/
│
├── port_checker.py
└── README.md
```

## 🔮 Future Improvements

- Add support for checking multiple ports.
- Allow users to enter a hostname or IP address.
- Display scan results in a table.
- Add a graphical user interface.
- Generate a port scanning report.

## 🎓 Learning Outcomes

- Understanding TCP/IP networking.
- Learning Python Socket programming.
- Understanding open and closed ports.
- Practicing basic cybersecurity concepts.

## 👩‍💻 Author

**Kavipriya E**

B.Tech – Artificial Intelligence and Data Science

## 📜 Disclaimer

This project is developed for educational purposes. Test only systems that you own or have explicit permission to assess.

---

<p align="center">
  ⭐ If you find this project useful, consider giving it a star!
</p>