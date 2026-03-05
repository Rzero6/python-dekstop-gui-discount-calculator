# Discount Calculator

A simple Python desktop application that calculates the final price of an item after applying a percentage discount. It demonstrates basic GUI development with Tkinter and input validation.

![App Screenshot](app%20screenshot/image1.png)
![App Screenshot](app%20screenshot/image2.png)
![App Screenshot](app%20screenshot/image3.png)
![App Screenshot](app%20screenshot/image4.png)

## Features

- Enter original price and discount percentage
- Validates numeric input and sensible ranges (price > 0, discount between 0 and 100)
- Displays the final price in Indonesian Rupiah format
- Shows error dialogs for invalid input

## Installation

1. **Create a virtual environment** (optional but recommended):

   ```bash
   python -m venv venv
   venv\Scripts\activate        # Windows
   # source venv/bin/activate    # macOS/Linux
   ```

## Running the Application

1. Make sure the virtual environment is activated:

   ```bash
   # Windows
   venv\Scripts\activate
   # macOS/Linux
   source venv/bin/activate
   ```

2. Run the application:

   ```bash
   python app.py
   ```

   A window will open where you can enter the original price and discount percentage. Click **Calculate** to see the final price.

3. When finished, deactivate the environment:

   ```bash
   deactivate
   ```

## Screenshots

The `app screenshot` folder contains example screenshots demonstrating:

- Normal calculation
- Invalid numeric input error
- Out-of-range discount error
- Non-positive price error

You can view them directly or open the folder in your file explorer.

## License

This project is open source and available under the MIT License. Feel free to modify and use as needed.
