# 🚀 Real-Time System Monitor Dashboard

**[English](#-real-time-system-monitor-dashboard-1) | [فارسی](#-داشبورد-مانیتورینگ-بلادرنگ-سیستم)**

</div>

---

## 🚀 Real-Time System Monitor Dashboard

A lightweight, premium-quality system monitoring application that runs locally in your system tray. It features a high-performance Python backend (FastAPI + WebSockets) and a stunning, futuristic frontend built with pure Vanilla JS and CSS Glassmorphism—no heavy frameworks required.

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-Async-009688?logo=fastapi)
![JavaScript](https://img.shields.io/badge/JavaScript-Vanilla-F7DF1E?logo=javascript)

---

### ✨ Features

- **Real-Time Telemetry:** Updates every 1 second via WebSockets with zero page reloads.
- **System Tray Integration:** Runs quietly in the background. Open the dashboard or kill the server straight from the system tray (`pystray`).
- **Futuristic Glassmorphism UI:**
  - Pure CSS `backdrop-filter: blur()` and glowing gradient borders.
  - Smooth, eased animations for progress bars and numbers.
  - Animated per-core CPU equalizer.
  - High-DPI Canvas sparkline for real-time network throughput (Up/Down).
- **Comprehensive Metrics:**
  - **CPU:** Total usage, per-core usage, frequency, and core count.
  - **Memory:** Total, used, available, and swap.
  - **Disk:** Total, used, free space, and real-time Read/Write IO speeds.
  - **Network:** Real-time Upload/Download speeds, total data transferred, and visual history.
  - **System:** Live uptime tracker.
- **Zero Frontend Dependencies:** Just plain HTML, CSS, and JS. No Node.js, npm, or build steps required.

---

### 🛠 Tech Stack

**Backend:**

- [FastAPI](https://fastapi.tiangolo.com/) (Async web framework)
- [Uvicorn](https://www.uvicorn.org/) (ASGI server)
- [psutil](https://github.com/giampaolo/psutil) (System and process utilities)
- [pystray](https://github.com/moses-palmer/pystray) (System tray icon)
- [Pillow](https://python-pillow.org/) (Procedural icon generation)

**Frontend:**

- HTML5
- CSS3 (Grid, Custom Properties, Glassmorphism, Keyframe Animations)
- Vanilla JavaScript (WebSockets, Canvas API, `requestAnimationFrame` tweening)

---

### 📁 Directory Structure

```text
system_monitor/
├── main.py            # FastAPI server, WebSocket logic, psutil metrics, pystray integration
├── index.html         # Self-contained UI (HTML + CSS + JS)
├── requirements.txt   # Python dependencies
└── README.md          # You are here
```

---

### ⚙️ Prerequisites

- **Python 3.10 or higher** (Due to the use of modern type hinting syntax in `main.py`).
- **OS-specific notes for Linux users:** `pystray` on Linux requires system libraries. If you are on Ubuntu/Debian, install them first:
  
  ```bash
  sudo apt-get install python3-gi gir1.2-gtk-3.0 gir1.2-appindicator3-0.1
  ```

---

### 🚀 Installation & Setup

1. **Clone or create the project directory:**
   Create a folder named `system_monitor` and place `main.py`, `index.html`, and `requirements.txt` inside it.

2. **Open your terminal** and navigate to the project folder:
   
   ```bash
   cd path/to/system_monitor
   ```

3. **Create and activate a virtual environment:**
   
   - **Windows:**
     
     ```powershell
     python -m venv venv
     .\venv\Scripts\activate
     ```
   - **macOS / Linux:**
     
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```

4. **Install the dependencies:**
   
   ```bash
   pip install -r requirements.txt
   ```

---

### 💻 How to Run

1. Ensure your virtual environment is activated.
2. Run the main script:
   
   ```bash
   python main.py
   ```
3. A **system tray icon** will appear (a dark tile with neon bars).
4. **Right-click** the tray icon and select **"Open Dashboard"**. (Or double-click it).
5. Your default browser will open to `http://127.0.0.1:8000` displaying the live dashboard.
6. To stop the server, right-click the tray icon and select **"Exit Server"**.

---

### 🐛 Troubleshooting

**Issue:** VS Code shows yellow squiggly lines under imports (`Import 'fastapi' could not be resolved`).
**Fix:** This means VS Code is not using your virtual environment.

1. Press `Ctrl + Shift + P` (or `Cmd + Shift + P` on Mac).
2. Type `Python: Select Interpreter` and hit Enter.
3. Select the interpreter that points to `./venv/Scripts/python.exe` (or `./venv/bin/python` on Mac/Linux).

**Issue:** The tray icon doesn't appear on Linux.
**Fix:** Ensure you have the required GTK/AppIndicator dependencies installed (see the Prerequisites section).

**Issue:** Dashboard opens but says "RECONNECTING" in red.
**Fix:** Ensure port `8000` is not already being used by another application. If it is, change the `port=8000` parameter in `main.py` inside the `_run_server()` function.

---

### 📜 License

This project is open-source and available under the MIT License.

<br>

---

---

## 🚀 داشبورد مانیتورینگ بلادرنگ سیستم

یک برنامه‌ی مانیتورینگ سیستم سبک و باکیفیت که به صورت محلی و از داخل System Tray اجرا می‌شود. این برنامه از یک بک‌اند پرسرعت پایتونی (FastAPI + WebSockets) و یک فرانت‌اند فوق‌العاده و مدرن با Vanilla JS و افکت شیشه‌ای CSS (Glassmorphism) بهره می‌برد—بدون نیاز به فریمورک‌های سنگین.

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-Async-009688?logo=fastapi)
![JavaScript](https://img.shields.io/badge/JavaScript-Vanilla-F7DF1E?logo=javascript)

---

### ✨ ویژگی‌ها

- **تله‌متری بلادرنگ:** هر ۱ ثانیه از طریق WebSockets به‌روزرسانی می‌شود، بدون نیاز به رفرش صفحه.
- **یکپارچگی با System Tray:** به آرامی در پس‌زمینه اجرا می‌شود. می‌توانید داشبورد را باز کنید یا سرور را مستقیماً از آیکون System Tray (`pystray`) متوقف کنید.
- **رابط کاربری فوتوریستیک با Glassmorphism:**
  - استفاده از CSS خالص با `backdrop-filter: blur()` و حاشیه‌های گرادیانی درخشان.
  - انیمیشن‌های نرم و روان برای نوارهای پیشرفت و اعداد.
  - اکولایزر متحرک برای هر هسته‌ی CPU.
  - نمودار Sparkline با کیفیت بالا (High-DPI) روی Canvas برای نمایش بلادرنگ ترافیک شبکه (آپلود/دانلود).
- **متریک‌های جامع:**
  - **CPU:** میزان استفاده‌ی کلی، استفاده به تفکیک هسته، فرکانس و تعداد هسته‌ها.
  - **حافظه (Memory):** کل، استفاده‌شده، در دسترس و Swap.
  - **دیسک:** کل فضا، فضای استفاده‌شده، فضای آزاد و سرعت‌های بلادرنگ خواندن/نوشتن.
  - **شبکه:** سرعت‌های بلادرنگ آپلود/دانلود، حجم کل داده‌ی منتقل‌شده و تاریخچه‌ی بصری.
  - **سیستم:** ردیاب زنده‌ی مدت زمان روشن بودن سیستم (Uptime).
- **بدون وابستگی در فرانت‌اند:** فقط HTML، CSS و JS خالص. نیازی به Node.js، npm یا مراحل بیلد نیست.

---

### 🛠 پشته‌ی فناوری (Tech Stack)

**بک‌اند:**

- [FastAPI](https://fastapi.tiangolo.com/) (فریمورک وب Async)
- [Uvicorn](https://www.uvicorn.org/) (سرور ASGI)
- [psutil](https://github.com/giampaolo/psutil) (ابزارهای سیستم و پردازش‌ها)
- [pystray](https://github.com/moses-palmer/pystray) (آیکون System Tray)
- [Pillow](https://python-pillow.org/) (ساخت رویه‌ای آیکون)

**فرانت‌اند:**

- HTML5
- CSS3 (Grid، Custom Properties، Glassmorphism، انیمیشن‌های Keyframe)
- Vanilla JavaScript (WebSockets، Canvas API، تویینینگ با `requestAnimationFrame`)

---

### 📁 ساختار پوشه‌ها

```text
system_monitor/
├── main.py            # سرور FastAPI، منطق WebSocket، متریک‌های psutil، یکپارچگی با pystray
├── index.html         # رابط کاربری یکپارچه (HTML + CSS + JS)
├── requirements.txt   # وابستگی‌های پایتون
└── README.md          # همین فایل
```

---

### ⚙️ پیش‌نیازها

- **پایتون نسخه‌ی 3.10 یا بالاتر** (به دلیل استفاده از syntax مدرن type hinting در `main.py`).
- **نکته‌ی مخصوص کاربران لینوکس:** کتابخانه‌ی `pystray` در لینوکس به کتابخانه‌های سیستمی نیاز دارد. اگر از اوبونتو/دبیان استفاده می‌کنید، ابتدا این‌ها را نصب کنید:
  
  ```bash
  sudo apt-get install python3-gi gir1.2-gtk-3.0 gir1.2-appindicator3-0.1
  ```

---

### 🚀 نصب و راه‌اندازی

1. **پوشه‌ی پروژه را بسازید یا کلون کنید:**
   یک پوشه با نام `system_monitor` بسازید و فایل‌های `main.py`، `index.html` و `requirements.txt` را داخل آن قرار دهید.

2. **ترمینال را باز کنید** و به پوشه‌ی پروژه بروید:
   
   ```bash
   cd path/to/system_monitor
   ```

3. **محیط مجازی (virtual environment) بسازید و فعال کنید:**
   
   - **ویندوز:**
     
     ```powershell
     python -m venv venv
     .\venv\Scripts\activate
     ```
   - **مک / لینوکس:**
     
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```

4. **وابستگی‌ها را نصب کنید:**
   
   ```bash
   pip install -r requirements.txt
   ```

---

### 💻 نحوه‌ی اجرا

1. مطمئن شوید محیط مجازی فعال است.
2. اسکریپت اصلی را اجرا کنید:
   
   ```bash
   python main.py
   ```
3. یک **آیکون در System Tray** ظاهر می‌شود (یک تایل تیره با نوارهای نئونی).
4. روی آیکون **راست‌کلیک** کنید و **"Open Dashboard"** را انتخاب کنید. (یا روی آن دابل‌کلیک کنید).
5. مرورگر پیش‌فرض شما آدرس `http://127.0.0.1:8000` را باز می‌کند و داشبورد زنده را نمایش می‌دهد.
6. برای توقف سرور، روی آیکون راست‌کلیک کرده و **"Exit Server"** را انتخاب کنید.

---

### 🐛 رفع اشکال

**مشکل:** VS Code زیر importها خط زرد چین نمایش می‌دهد (`Import 'fastapi' could not be resolved`).
**راه‌حل:** یعنی VS Code از محیط مجازی شما استفاده نمی‌کند.

1. کلید `Ctrl + Shift + P` را بزنید (یا `Cmd + Shift + P` در مک).
2. عبارت `Python: Select Interpreter` را تایپ کرده و اینتر بزنید.
3. مفسری (interpreter) را انتخاب کنید که به `./venv/Scripts/python.exe` (یا `./venv/bin/python` در مک/لینوکس) اشاره می‌کند.

**مشکل:** آیکون Tray در لینوکس نمایش داده نمی‌شود.
**راه‌حل:** مطمئن شوید کتابخانه‌های GTK/AppIndicator موردنیاز نصب شده‌اند (به بخش پیش‌نیازها مراجعه کنید).

**مشکل:** داشبورد باز می‌شود اما پیام قرمز "RECONNECTING" نمایش می‌دهد.
**راه‌حل:** مطمئن شوید پورت `8000` توسط برنامه‌ی دیگری استفاده نشده است. در غیر این صورت، پارامتر `port=8000` را در `main.py` داخل تابع `_run_server()` تغییر دهید.

---

### 📜 لایسنس

این پروژه متن‌باز است و تحت لایسنس MIT منتشر شده است.
