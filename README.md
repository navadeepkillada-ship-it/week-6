# 🌤️ Weather App Using Python API

## 📌 Project Description

This project is a simple Python application that fetches real-time weather information for a city using the **OpenWeatherMap API**. It demonstrates how to make HTTP requests, work with JSON data, and display weather details in a user-friendly format.

---

## ✨ Features

* Fetches current weather data for a specified city.
* Displays:

  * 🌥️ Weather description
  * 🌡️ Temperature (°C)
  * 💧 Humidity (%)
* Handles API request errors gracefully.
* Uses the `requests` library for making HTTP requests.

---

## 🛠️ Technologies Used

* Python 3
* Requests Library
* OpenWeatherMap API

---

## 📂 Project Structure

```
weather-api/
│── always_api.py
│── README.md
```

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/weather-api.git
```

### 2. Navigate to the Project Folder

```bash
cd weather-api
```

### 3. Install Required Library

```bash
pip install requests
```

### 4. Get an API Key

1. Create an account on OpenWeatherMap.
2. Generate a free API key.
3. Replace the API key in the code:

```python
API_key = "YOUR_API_KEY"
```

---

## ▶️ Run the Program

```bash
python always_api.py
```

---

## 📋 Sample Output

```
we hit the API
weather is scattered clouds
temperature is 21.4
humidity is 68
```

---

## 📖 What I Learned

* Working with REST APIs.
* Sending HTTP GET requests using Python.
* Parsing JSON responses.
* Using f-strings to build URLs.
* Handling API response status codes.
* Displaying formatted output.

---

## 🔮 Future Improvements

* Allow users to enter any city name.
* Add wind speed and pressure information.
* Display weather icons.
* Create a graphical user interface (GUI).
* Save weather history to a file.
* Add 5-day weather forecast support.

---

## 🤝 Contributing

Contributions are welcome! Feel free to fork the repository and submit a pull request.

---

## 📜 License

This project is open-source and available under the MIT License.
