# Customer Support Prompting Evaluation

## Introduction

This project evaluates the effectiveness of Zero-Shot and One-Shot prompting techniques in handling customer support queries for an e-commerce platform, Chic Boutique. A total of 20 common customer queries were tested using both methods.

Each response was evaluated based on three key criteria: relevance, coherence, and helpfulness. The goal of this evaluation is to compare how well each prompting technique performs in generating accurate, clear, and useful customer support responses.

| Query # | Customer Query | Method | Response | Relevance | Coherence | Helpfulness |
|--------|----------------|--------|----------|-----------|-----------|-------------|
| 1 | How do I track my order? | Zero-Shot | "Hi there! Thank you for reaching out to Chic Boutique. I'd be happy to help you with tracking your order.

To check the status of your order, please log in to your account on our website and navigate to the 'Order History' section. You should see a list of all your past orders, including the current one. Click on the order number or the date range to view more details.

Alternatively, you can also track your order by clicking on this link: [insert tracking link]. Please note that tracking information is only available for orders that have shipped and are in transit.

If you're having trouble finding your order in either of these locations, feel free to reply to this email or give me a call at 555-555-5555. I'd be more than happy to assist you further." |5 | 5 | 5 |
| 1 | How do I track my order? | One-Shot | "Tracking information for your order can be found in the 'Order Details' section of your account on our website. If you're having trouble locating it, please let me know and I'll be happy to assist you further. You can also contact our shipping provider directly via their website or by calling them at 1-800-CHIC-BOUTIQUE (1-800-242-4280). They should be able to provide you with the most up-to-date information on the status of your order." | 5 | 4 | 5 |
| 2 | My discount code is not working. | Zero-Shot | Thank you so much for reaching out to us at Chic Boutique. I'm more than happy to help you with your concern.

To troubleshoot the issue with your discount code, can you please provide me with a few details? What was the code you're trying to use, and what's the error message you're seeing when you try to apply it?

Also, just to confirm, did you find the code on our website or somewhere else? I'll do my best to look into this for you and get your discount applied as soon as possible. | 5 | 5 | 5 |
| 2 | My discount code is not working. | One-Shot | "Sorry to hear that your discount code isn't working. Can you please provide me with the code itself and I'll be happy to check if it's active or expired? Additionally, can you confirm which item(s) or product category you're trying to apply the code to? That way, I can look into this for you and try to find a solution." | 5 | 4 | 5 |
| 3 | Can I return a product after 30 days? | Zero-Shot | At Chic Boutique, we strive to provide the best possible shopping experience for our customers. Regarding your question about returns, please note that all sales are final within 30 days of purchase. This means that you will not be able to return any items more than 30 days after they were purchased.

However, if the item is defective or was shipped in error, we may be able to offer a replacement or refund under our standard return policy. Please contact our customer service team and provide us with your order number and a detailed description of the issue, so we can assist you further.

If you have any other questions or concerns, feel free to ask! | 5 | 5 | 4 |
| 3 | Can I return a product after 30 days? | One-Shot | Unfortunately, our return policy only allows returns within 30 days of delivery. After that time frame, we cannot accept returns or exchanges. However, if you have any questions about the item or would like to initiate a return, please let me know and I'll be happy to assist you further! | 5 | 3 | 4 |
| 4 | How long does shipping take? | Zero-Shot | At Chic Boutique, we strive to get your orders to you as quickly and efficiently as possible!

Our standard shipping options typically take 3-7 business days within the continental United States. However, please note that delivery times may vary depending on your location.

For international orders, please allow 7-14 business days for delivery.

If you'd like to track the status of your order, you can log into your account and click on the "Order Tracking" link. You'll also receive an email with tracking information as soon as your order ships.

If you have any further questions or concerns about shipping, feel free to ask! | 5 | 5 | 5 |
| 4 | How long does shipping take? | One-Shot | "At Chic Boutique, we strive to get your orders to you as quickly as possible. Standard shipping typically takes 3-7 business days within the continental United States, while expedited shipping options are available for an additional fee." | 5 | 4 | 3 |
| 5 | Where can I see my order history? | Zero-Shot | Hello there, darling!

To view your order history with Chic Boutique, please log in to your account on our website. Here's how you can do it:

1. Click on the "Account" tab at the top right corner of the page.
2. Select "Order History" from the dropdown menu.
3. You will be taken to a page displaying all your past orders, including order numbers, dates, and details.

If you're having trouble accessing your account or can't find your order history, please feel free to contact us directly at [support@chicboutique.com](mailto:support@chicboutique.com) or give us a call at 1-800-CHIC-15 (1-800-244-2535). We're here to help!

Is there anything else I can assist you with today? | 5 | 5 | 5 |
| 5 | Where can I see my order history? | One-Shot | "Our order history can be viewed by logging into your account on our website. You will need to enter your email address and password to access this information. If you're having trouble accessing your account, feel free to contact us, and we'll be happy to assist you in retrieving your order history." | 5 | 4 | 5 |
| 6 | I received a damaged product. | Zero-Shot | "Thank you for reaching out to us at Chic Boutique. Sorry to hear that the product you received is damaged. I'd be happy to help you resolve this issue.

Can you please provide me with your order number and a detailed description of the damage? Additionally, did you receive the product from our shipping carrier or was it delivered by our team directly?

I'll do my best to assist you in getting a replacement or refund for the damaged item. Your satisfaction is our top priority, and I appreciate your patience as we work together to find a solution." | 5 | 5 | 5 |
| 6 | I received a damaged product. | One-Shot | "I apologize for the inconvenience. We take situations like this very seriously, and I'd be happy to help you resolve the issue. Can you please provide me with your order number and a photo of the damaged item? Additionally, would you like us to send out a replacement or offer a store credit/refund? Please know that we'll do our best to make it right for you." | 5 | 5 | 4 |
| 7 | Can I change my delivery address? | Zero-Shot | Hello there! Thank you for reaching out to Chic Boutique's customer support. 

Yes, of course, you can update your delivery address. To do this, please log in to your account on our website and navigate to the 'Order History' section. Find the order for which you'd like to make changes and click on the 'Edit Order' button. From there, you'll be able to modify your shipping address.

Alternatively, if you're having trouble finding your order or would prefer to contact us directly, please reply to this message with your order number and a brief description of the address change you'd like to make. Our team will be happy to assist you further.

Please note that any changes made after the order has shipped may incur an additional delivery fee. However, if you have already received your order and would like to return or exchange it for a different size/color, we can help with that as well.

Is there anything else I can help you with today? | 5 | 5 | 5 |
| 7 | Can I change my delivery address? | One-Shot | "Of course, you can! If you need to update your delivery address, simply log in to your account on our website and navigate to the order details. From there, you'll see an option to edit your shipping address. Alternatively, you can also contact our customer service team via phone or email, and we'll be happy to assist you with changing your delivery address." | 5 | 4 | 5 |
| 8 | What payment methods do you accept? | Zero-Shot | At Chic Boutique, we accept a variety of convenient payment methods to make shopping with us as easy as possible. We accept:

* Credit and debit cards (Visa, Mastercard, American Express, Discover)
* Online banking transfers (for customers who prefer to pay via their bank account)
* PayPal
* Apple Pay and Google Pay (for our mobile app users)

We do not accept cash payments in-store, but you can use your credit or debit card for this purpose. If you have any questions about a specific payment method, feel free to ask! | 4 | 5 | 5 |
| 8 | What payment methods do you accept? | One-Shot | "We accept all major credit cards, including Visa, Mastercard, American Express, and Discover, as well as PayPal. You can also pay with our secure online payment options, such as Apple Pay and Google Pay." | 5 | 5 | 5 |
| 9 | How do I cancel my order? | Zero-Shot | "Hello and thank you for reaching out to Chic Boutique. I'm happy to help you with your inquiry.

To assist you with cancelling your order, please provide me with the following information:

1. Your order number (you can find this on the confirmation email or the order summary page on our website)
2. The reason for cancellation (this will help us understand the situation and make the process smoother)

Once I have this information, I'll be more than happy to guide you through the cancellation process. Please note that we aim to process cancellations as soon as possible, but please allow a few business days for changes to take effect.

Also, if you're experiencing any issues with your order or would like to discuss an alternative solution, feel free to let me know and I'll do my best to resolve it for you."

Would you like to provide the order number and reason for cancellation? | 5 | 5 | 5 |
| 9 | How do I cancel my order? | One-Shot | "I'm so sorry to hear that you'd like to cancel your order. To process a cancellation, please contact our customer service team within 24 hours of placing your order. We'll need to verify some information from you, such as the order number and your reason for cancellation (if applicable). Once we've received this information, we'll do our best to cancel your order and issue a full refund or store credit, whichever was originally selected. If you're in contact with us via phone, please be prepared to provide your order number. If you're contacting us through email, please reply to the confirmation email you received after placing your order. We appreciate your understanding and apologize for any inconvenience this may cause." | 5 | 5 | 5 |
| 10 | When will my refund be processed? | Zero-Shot | "Thank you so much for reaching out to us at Chic Boutique. I'd be happy to help with your inquiry about the refund processing.

Could you please provide me with your order number or the email address associated with your original purchase? This information will allow me to look up your specific return and provide a more accurate update on when your refund is expected to be processed.

Additionally, I want to let you know that refunds for returns received within the designated return window typically take 3-5 business days to process once we receive the returned item. However, please note that processing times may vary depending on our payment processor and other factors.

If there's anything else I can assist you with or if you have any further questions, feel free to ask! | 5 | 5 | 4 |
| 10 | When will my refund be processed? | One-Shot | "For all returns, please allow 5-7 business days for processing and 3-5 business days for your refund to be issued back to the original payment method. You will receive an email notification once your refund has been processed." | 5 | 4 | 5 |
| 11 | Do you offer cash on delivery? | Zero-Shot | Hello! Thank you for reaching out to Chic Boutique. Unfortunately, we do not currently offer cash on delivery as part of our standard shipping options. However, we do offer the option to pay by credit/debit card or PayPal at the time of checkout.

That being said, some courier services may allow for cash pickup upon delivery in certain areas. If you'd like to explore this option further, please contact our customer service team and we'll be happy to check with the courier services that deliver to your area.

Additionally, if you're looking to make a purchase from us and would prefer to pay by cash, we do offer the option to have items sent to a local pickup location. Please let me know if this is something you'd be interested in, and I'll be happy to assist you further! | 5 | 4 | 5 |
| 11 | Do you offer cash on delivery? | One-Shot | "We do not currently offer cash on delivery. However, we do offer various payment options including credit card, net banking, and debit card. If you have any further questions or concerns about our payment options, please let me know!" | 5 | 5 | 4 |
| 12 | Why was my payment declined? | Zero-Shot | I'm so sorry to hear that your payment was declined. Can you please tell me a little more about what happened? What type of payment method did you use and where did it say the payment was declined?

If you're using a credit card, it's possible that there were issues with the expiration date, CVV code, or transaction amount. If you're paying by debit card, there might be problems with your account balance or overdraft limits.

Additionally, we've recently experienced some technical issues with our payment gateway, so I'd like to check if this was the cause of the problem. Can you please confirm your order number and payment method so I can look into it further? | 5 | 5 | 4 |
| 12 | Why was my payment declined? | One-Shot | "I apologize for the inconvenience. Our system indicates that there might be an issue with the expiration date or the card's validity. I'd be happy to help you investigate further. Can you please confirm your payment method and the order number associated with your recent purchase? Additionally, did you receive any error messages during the checkout process?" | 5 | 5 | 5 |
| 13 | Can I exchange my item? | Zero-Shot | At Chic Boutique, we want to ensure you're completely satisfied with your purchase. However, our exchange policy does have some conditions.

To be eligible for an exchange, the item must be in its original condition, with all tags and packaging intact. Additionally, the item must be returned within 14 days of delivery.

If these conditions are met, please contact our customer support team via phone or email, and we'll guide you through the process. We may also require a return merchandise authorization (RMA) number to facilitate the exchange.

Additionally, if you'd like to make changes to your order after it's been shipped, please note that we can't accommodate exchanges once the item has been delivered.

Can I assist you further with this? | 5 | 5 | 5 |
| 13 | Can I exchange my item? | One-Shot | "Of course! You can exchange your item for the same style, size, or color within 7 days of delivery. Please see our website for a full list of requirements and procedures for exchanges." | 5 | 4 | 5 |
| 14 | How do I contact customer support? | Zero-Shot | Hello and thank you for reaching out to Chic Boutique! We're here to help you with any questions or concerns.

To contact our customer support team, you have a few options:

1. **Email**: You can send us an email at [support@chicboutique.com](mailto:support@chicboutique.com). Our team will respond to your inquiry as soon as possible.
2. **Phone**: You can reach us by phone at 1-800-CHIC-123 (1-800-242-4423) during our business hours, Monday through Friday from 9am to 5pm EST.
3. **Live Chat**: If you'd prefer to chat with us in real-time, feel free to start a live chat session on our website by clicking the "Chat with Us" button at the bottom of any page. We'll be happy to assist you immediately.
4. **Social Media**: You can also reach out to us through our social media channels - just send us a message or post your question, and we'll get back to you as soon as possible.

We're always here to help, so please don't hesitate to contact us if you have any questions or need assistance with your Chic Boutique purchase. | 5 | 5 | 5 |
| 14 | How do I contact customer support? | One-Shot | "We're happy to help you with any questions or concerns you may have. You can reach us through our website's 'Contact Us' page, where you'll find a form that allows you to send us a message. We also have multiple contact options available, including phone and email support, listed on the same page. If you'd prefer to speak with someone immediately, we're available 24/7 to help you." | 5 | 5 | 5 |
| 15 | Is international shipping available? | Zero-Shot | Yes, we do offer international shipping! At Chic Boutique, we strive to bring our stylish and trendy products to customers all around the world.

To find out if your specific item is eligible for international shipping, I can check that for you. Please provide me with your order number or the product name and size/color, so I can look it up in our system.

Additionally, please note that due to various customs regulations and import fees, there may be an additional charge for international shipping. However, we're committed to transparency and will always inform you of any applicable costs upfront.

Would you like me to provide more information on international shipping rates or details? | 4 | 5 | 5 |
| 15 | Is international shipping available? | One-Shot | "At Chic Boutique, we do offer international shipping options. However, please note that you will be responsible for any additional customs fees and duties that may apply to your order. You can view our full shipping policy on our website by clicking on the 'Shipping' tab in the footer section." | 4 | 5 | 5 |
| 16 | What is your return policy? | Zero-Shot | Hello there, lovely! At Chic Boutique, we want to ensure that you're completely satisfied with your purchase. Our return policy is as follows:

We offer a 14-day return window from the date of delivery for all online and in-store purchases.

To initiate a return, please contact our customer service team via phone or email within the 14-day timeframe. We'll be happy to provide you with a Return Merchandise Authorization (RMA) number and instructions on how to proceed.

Please note that items must be in their original condition with all tags, packaging, and accessories included. We also require that returns are shipped back to us at your own expense unless the item is defective or was sent in error.

If you're returning an item due to a defect or our mistake, we'll provide a prepaid return shipping label. If it's not one of those cases, you can use a trackable shipping method and keep the tracking number for proof of delivery.

Once we receive your returned items, we'll process a full refund within 5-7 business days.

If you have any questions or concerns about our return policy, feel free to ask! We're here to help. | 4 | 5 | 4 |
| 16 | What is your return policy? | One-Shot | "We offer a 30-day return policy for unused items with their original tags, or proof of purchase. Please note that returns are only accepted in their original condition and cannot be exchanged for cash. If you have any further questions or concerns, please don't hesitate to contact us." | 5 | 5 | 5 |
| 17 | Can I apply multiple coupons? | Zero-Shot | At Chic Boutique, we appreciate your enthusiasm for our promotions!

Unfortunately, we currently only allow one coupon code to be used per order. However, we do offer some alternatives:

- Use both a percentage-off and a dollar-off coupon
- Apply a coupon that doubles the value of another item in your cart
- If you have a loyalty card with a discount, use that instead

If you'd like more information on any of these options or need help selecting the best code for your order, please let me know! | 5 | 5 | 5 |
| 17 | Can I apply multiple coupons? | One-Shot | "We appreciate your enthusiasm for shopping with us, but unfortunately, we only allow one coupon per purchase. If you'd like to use multiple discounts, we recommend selecting the ones that offer the greatest value and applying them accordingly." | 5 | 4 | 5 |
| 18 | Why is my order delayed? | Zero-Shot | "Hi there! I'm so sorry to hear that your order is delayed. I'd be happy to help you with this. Can you please tell me a little bit more about the order, such as the order number or the date it was placed? Additionally, did you receive any communication from our team regarding the delay? Your patience and understanding are greatly appreciated, and I'm here to assist you in resolving this issue. We'll do our best to get your order to you as soon as possible." | 5 | 5 | 4 |
| 18 | Why is my order delayed? | One-Shot | "I apologize for the delay in your order. Our system indicates that there was an unexpected high volume of orders placed recently, which has caused a slight backlog in our shipping department. I've checked on the status of your specific order and it's expected to ship out within 3-5 business days. You will receive an email with tracking information as soon as your order is processed. If you have any further questions or concerns, please don't hesitate to reach out to us." | 5 | 4 | 5 |
| 19 | How do I reset my account password? | Zero-Shot | To reset your account password on our website, please follow these steps:

1. Go to the Chic Boutique login page and click on "Forgot Password".
2. Enter your registered email address or username associated with your account.
3. Click on the "Reset Password" button.
4. You will receive an email from us with a link to reset your password. Please check your inbox, including any spam folders, for this email.
5. Click on the link in the email to access our password reset page.
6. Enter your new password and confirm it by re-entering it in the next field.
7. Click on the "Reset Password" button to save your changes.

If you have any trouble or issues during the process, please feel free to contact our customer support team at [support@chicboutique.com](mailto:support@chicboutique.com) for assistance.

Additionally, if you are unable to receive emails from us, please make sure that your email address is up-to-date in your account settings and that you have allowed emails from Chic Boutique's domain.

We hope this helps! Let me know if you have any other questions or concerns. | 5 | 5 | 5 |
| 19 | How do I reset my account password? | One-Shot | "Thank you for reaching out to Chic Boutique. To reset your account password, please click on the 'Forgot Password' link on our website and follow the prompts. You will need to enter your email address or username associated with your account, and we'll send you a password reset link. If you're having trouble accessing this feature, feel free to contact us directly at [support@chicboutique.com](mailto:support@chicboutique.com) or call us at 1-800-CHIC-BOUTIQUE (1-800-244-2288). We'll be happy to assist you in resetting your password." | 5 | 4 | 5 |
| 20 | Are there any ongoing offers? | Zero-Shot | "Hello there! Thank you for reaching out to Chic Boutique. Yes, we currently have a few exciting offers going on.

Firstly, our Spring Florals sale is happening now until March 31st. You can enjoy up to 20% off on all floral dresses and tops from our new collection. Use code SPRINGFLORAL at checkout to redeem your discount.

Additionally, if you spend over $200, we'll throw in a FREE matching hat or scarf. Just use the code HATSONME at checkout to receive your complimentary gift.

Lastly, for a limited time only, we're offering buy-one-get-one-50% off on all denim pieces. Don't miss out on this amazing opportunity to update your wardrobe!

Would you like me to guide you through any of these offers or answer any questions you may have?" | 5 | 5 | 4 |
| 20 | Are there any ongoing offers? | One-Shot | "Yes, we currently have a 'Buy One Get One Free' deal on all dresses in our summer collection. Additionally, use the code BOGO20 at checkout to receive 20% off your next purchase over $100. We also have a loyalty program that rewards repeat customers with exclusive discounts and early access to new arrivals." | 5 | 5 | 5 |

## Analysis

Based on the evaluation results, both Zero-Shot and One-Shot prompting techniques performed well across most customer queries.

Zero-Shot responses were generally more detailed and conversational. They often included step-by-step instructions, additional context, and follow-up assistance, making them more helpful in handling complex queries such as order tracking, refunds, and damaged products.

One-Shot responses were more concise and direct. While they maintained high relevance and clarity, they sometimes lacked the depth and detail provided by Zero-Shot responses. This made them slightly less helpful in scenarios where users might need more guidance.

In terms of coherence, both methods consistently produced clear and understandable responses with minimal issues.

Overall, Zero-Shot prompting demonstrated a slight advantage in helpfulness due to its completeness, while One-Shot prompting was more efficient and time-saving.

## Conclusion

Both Zero-Shot and One-Shot prompting techniques are effective for generating customer support responses.

Zero-Shot prompting is better suited for detailed, user-friendly interactions where additional explanation and guidance are beneficial. In contrast, One-Shot prompting is ideal for quick, concise responses that address the user's query efficiently.

A balanced approach that combines the strengths of both methods can provide the best overall customer experience by ensuring responses are both informative and efficient.
