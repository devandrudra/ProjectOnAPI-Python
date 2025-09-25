# What is API
An API (Application Programming Interface) is like a waiter in a restaurant:

You (the user/program) sit at the table and place an order (request).

The waiter (API) takes your order to the kitchen (the system/service).

The kitchen prepares the food (data or result).

The waiter brings it back to you, without you needing to know how the kitchen works.

So basically:
👉 "An API is a messenger that allows two different software or systems to talk to each other and exchange information.
"

For example:

When you use a weather app, it calls a weather API to get the latest temperature from a server.

When you log in with Google/Facebook, the app uses their API to check your account.

# What I used
I used International Space Station Current API to know the current Location
<br>
which response in JSON format

response from url gives response code


# What is Response Code
A response code (also called status code) is a number the server sends back with the API response to tell you what happened with your request.

Think of it like when you send a letter and get a stamp back that says Delivered, Returned, or Not Found.

Here are the most common ones you’ll see in APIs:

1xx codes = “Informational responses”<br>
➡️ They mean: “I got your request, I’m still working on it, hold on.”

200 → ✅ Success (everything worked fine, you got your data).

201 → ✨ Created (something new was successfully made, e.g., a new user).

400 → ❌ Bad Request (you sent something wrong, maybe a typo in the URL).

401 → 🔑 Unauthorized (you need to log in or provide the right API key).

403 → 🚫 Forbidden (you’re not allowed to access this).

404 → 🔍 Not Found (the thing you asked for doesn’t exist).

500 → 💥 Server Error (problem on their side, not yours).
5xx = “Server Error”
➡️ It means: “The problem is not with you (the client), but with the server.”

👉 In Python, from the example I gave you earlier, you can check the response code like this:

print(response.status_code)


If it prints 200, that means your request worked perfectly.



# 🎤 Kanye Says...

A fun little Python GUI app that fetches random Kanye West quotes using the Kanye Rest API
 and displays them in a simple Tkinter window.

When you click on Kanye’s face, a new quote appears instantly!

## 🚀 Features

Simple Tkinter GUI

Fetches quotes dynamically using Requests

Updates the canvas text with Kanye’s wisdom

Uses custom background and Kanye button images

## 🖼️ Demo

The app looks like this when running:

 -------------------------
|   Kanye Quote Goes HERE |
|                         |
|       [ Kanye Img ]     |
 -------------------------

🛠️ Tech Stack

Python 3

Tkinter (GUI)

Requests (API calls)

## 📂 Project Structure
.
├── main.py                # App code
└── kanyeresource/         # Image assets
    ├── background.png
    └── kanye.png




# 🌅 Sunrise & Sunset Time Converter (IST)

A simple Python script that fetches sunrise and sunset times for a given location using the Sunrise-Sunset API
 and converts them from UTC to Indian Standard Time (IST).

🛠## ️ Features

Fetches sunrise and sunset times dynamically via API

Converts UTC times to IST (UTC +5:30)

Prints current time along with sunrise and sunset times

Works for any latitude and longitude













Reference -
<br>
https://www.latlong.net/ <br>
https://api.kanye.rest/<br>
https://sunrise-sunset.org/api<br>
