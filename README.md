# Webshopi(Console Based)

Webshopi is a simple Python command-line application that simulates an online shopping experience. It allows users to log in, browse products by category, choose products to buy, select payment methods, and receive a GST receipt for their purchases.

## Features

- **User Login:** Enter your username and password to access the shop.
- **Product Catalog:** Browse products by category and view prices.
- **Purchase Products:** Select a category and a product to buy.
- **Payment Methods:** Choose from Credit Card, Google Pay, Paytm, Net Banking, or Cash On Delivery (with OTP verification sent via email).
- **GST Calculation:** Automatic calculation of GST based on product category.
- **Receipt Generation:** Save a detailed receipt (`Reciept_of_Product.txt`) after successful purchase.

## Requirements

- Python 3.x
- Internet connection (for sending OTP emails via Gmail SMTP server)

## Usage

1. **Run the script:**
   ```bash
   python Web-product.py
   ```

2. **Follow prompts:**
   - Enter your username and password.
   - Choose whether to view product categories.
   - Select a category and product.(put accurate name of product category & product name because product is in dict its a case sensetive)
   - Choose a payment method and complete the payment process.
   - After successful payment, the receipt will be saved as `Reciept_of_Product.txt`.

3. **Cash On Delivery:**
   - You'll be asked for your email address.
   - An OTP will be sent to your email for verification.

## Notes

- The sample script uses hardcoded credentials (`Sany` for username, `123` for password).
- Email functionality requires a Gmail account with "App Passwords" enabled. Update `from_mail` and `app_password` in the code for your own Gmail.
- This is a demonstration project and should not be used for real transactions.

## Customization

- Add new products or categories by editing the `products` dictionary.
- Adjust GST rates as needed.
- Modify payment options and logic to suit your needs.

## License

This project is for educational purposes and is released under the MIT License.

## Author

Sandipy47
