Little Lemon API Endpoints for Peer Review Testing:

1. Static Content / Web Application Home:
   GET http://127.0.0.1:8000/

2. New User Registration Endpoint:
   POST http://127.0.0.1:8000/api/register/
   Payload (JSON): {"username": "learnerpeer", "password": "securepassword123"}

3. Secure Auth Token Generation Link:
   POST http://127.0.0.1:8000/api/api-token-auth/
   Payload (JSON): {"username": "learnerpeer", "password": "securepassword123"}

4. Menu API Operations:
   GET / POST: http://127.0.0.1:8000/api/menu/

5. Secure Booking Table APIs (Requires 'Authorization: Token <your_token>' header):
   GET / POST: http://127.0.0.1:8000/api/booking/tables/